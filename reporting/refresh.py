"""Refresh reporting extracts after Phase 2–4. Run with Python and pandas."""
from pathlib import Path
import pandas as pd

here = Path(__file__).resolve().parent
root = here.parent
def raw(name):
    return pd.read_csv(root / "data" / (name+".csv"),dtype=str,keep_default_na=False)

def output(frame, name):
    frame.to_csv(here / (name+".csv"),index=False,float_format="%.6f")

panel = pd.read_csv(root / "phase_2/outputs/vehicle_month.csv")
assets = raw("dim_vehicle")
keys = assets.set_index("asset_code").vehicle_key
people = pd.read_csv(root / "phase_3/outputs/vehicle_allocation.csv")
panel = panel.merge(people[["vehicle_key","asset_code","country","department","vehicle_class"]],
                    on="vehicle_key",validate="many_to_one",how="left")
assert panel.department.notna().all() and not panel.duplicated(["vehicle_key","month"]).any()
panel["eligible_hours"] = panel.available_h.where(panel.usage_valid)
panel["spare"] = panel.eligible_hours - panel.active_h
panel["spend"] = panel.total_cents/100
def aggregate(frame,groups):
    g=frame.groupby(groups,as_index=False).agg(assets=("vehicle_key","nunique"),
        eligible=("usage_valid","sum"),scheduled=("scheduled_h","sum"),
        available=("available_h","sum"),usable=("eligible_hours","sum"),
        active=("active_h","sum"),eur=("spend","sum"),jobs=("completed_work_order_count","sum"),
        repairs=("corrective_work_order_count","sum"),downtime=("usage_downtime_h","sum"))
    g["utilisation"]=g.active/g.usable
    g["availability"]=g.available/g.scheduled
    return g
dept=aggregate(panel,["month","department"])
all_fleet=aggregate(panel.assign(department="All fleet"),["month","department"])
dashboard=pd.concat([all_fleet,dept]).sort_values(["month","department"])
assert abs(all_fleet.eur.sum()-dept.eur.sum())<.01
output(dashboard,"monthly")
# Compare identical vehicles and calendar months in the two June–November periods.
valid=panel.loc[panel.usage_valid & panel.month.str[-2:].between("06","11")].copy()
valid["year"]=valid.month.str[:4]
valid["period"]=valid.month.str[-2:]
paired=valid[valid.groupby(["vehicle_key","period"]).month.transform("size").eq(2)]
def movement(groups):
    g=aggregate(paired,groups+["year"]).set_index(groups+["year"])
    a=g.xs("2025",level="year")
    b=g.xs("2026",level="year")
    assert a.eligible.equals(b.eligible)
    return pd.DataFrame(dict(pairs=a.eligible,vehicles=a.assets,prior=a.utilisation,
        current=b.utilisation,change_pp=100*(b.utilisation-a.utilisation),
        availability_pp=100*(b.availability-a.availability))).reset_index()
countries=movement(["country"])
segments=movement(["country","vehicle_class"]).sort_values("change_pp")
output(countries,"country")
output(segments,"matched_segments")
print(countries.round(3).to_string(index=False))
print(segments.iloc[[0,1,-2,-1]].round(4).to_string(index=False))
# Reconcile distinct jobs to same-reference ledger lines, including unallocated jobs.
jobs=raw("fact_work_order").drop_duplicates()
cost=raw("fact_cost").drop_duplicates()
cost["category"]=cost.category.str.strip().str.title()
cost["cents"]=cost.amount_eur.str.replace("EUR","",regex=False).str.strip().str.replace(",",".",regex=False).str.replace(".","",regex=False).astype(int)
maint=cost[cost.category.eq("Maintenance")]
assert set(jobs.order_ref)==set(maint.order_ref)
jobs=jobs.merge(maint[["order_ref","cents"]],on="order_ref",validate="one_to_one")
jobs["hours"]=jobs.down_h.astype(int)
jobs["type"]=jobs.work_type.str.strip().str.title()
jobs["eur"]=jobs.cents/100
systems=jobs.groupby(["type","system"],as_index=False).agg(jobs=("order_ref","size"),eur=("eur","sum"),hours=("hours","sum")).sort_values("eur",ascending=False)
systems["share"]=systems.eur/systems.eur.sum()
assert round(systems.eur.sum()*100)==maint.cents.sum()
output(systems,"maintenance")
print(systems.round(3).to_string(index=False))
# Reconstruct trailing cost components, including all signed credit postings.
token=cost.vehicle_key.str.strip()
cost["vehicle_key"]=pd.to_numeric(token.where(token.str.isdecimal(),token.map(keys)),errors="coerce")
cost["month"]=cost.date_key.map(raw("dim_date").set_index("date_key").full_date).str[:7]
selected=pd.read_csv(root/"phase_4/outputs/replacement_queue.csv").query("consistent_top10")
year=panel[panel.month.between("2025-12","2026-11")]
linked=year[["vehicle_key","asset_code","month"]].merge(cost,on=["vehicle_key","month"],validate="one_to_many")
parts=linked.groupby(["asset_code","category"]).cents.sum().unstack(fill_value=0).loc[selected.asset_code]
assert (parts.sum(axis=1).values==selected.cost_cents.values).all()
output((parts/100).reset_index(),"cost_components")
print(parts/100)
print(all_fleet.tail(2).to_string(index=False))
