# Fleet reporting guide

Use a working copy of the [workbook](../phase_5/outputs/fleet-q7/Fleet_investment.xlsx). It contains snapshots and formulas with no live data connection.

## Monthly sign-off

1. Preserve the previous close. Check the nine raw files for column changes, duplicate deliveries and calendar coverage. Keep both earlier exports for the historical audit. This demonstration covers a fixed 18 months. Adding December requires extending the calendar, analysis windows, reference checks, Excel ranges, validation lists and charts first.
2. Run the three notebooks in [order](../README.md#reproduce-the-analysis), then run `python reporting/refresh.py` without optimisation. Stop on a failed check. Inspect the exceptions with Fleet Services and record the resolution before the next close. For this snapshot expect 17,267 unique vehicle-months and €13,258,904.76 assigned. Reconcile the remaining €19,714.68 separately.
3. Import monthly.csv with month as text (YYYY-MM). Paste the 90 data rows as values into Monthly!B6:O95. Keep the lookup formulas in P. Confirm 18 months × five selections. Compare All fleet with the sum of the four departments for additive values. Never sum all five selections. Calculate utilisation from total valid active hours divided by eligible available hours. Availability uses available divided by scheduled hours.
4. Change Dashboard!C5 and F5. Check the first month, last month and one department against monthly.csv. Review exceptions and month-on-month movements with Operations. Check workshop totals separately because ten orders lack a usable panel match.
5. Match Evidence by asset code against replacement_queue.csv and review the five rows against cost_components.csv. Update the source values in Evidence and Components if the cohort or amounts change. Preserve formulas and verify totals by asset. Recalculate in Excel, confirm every Checks result is OK and reset Drivers!C7 to zero. Reissue static figures and the paper separately after sign-off. The script updates CSVs only.

## What would change the investment case?

All rates below are synthetic planning assumptions. No market estimates or company policies were used.

| Input | Why it is in the model | Evidence needed |
|---|---|---|
| Three years at 6% nominal | Compare equal service to November 2029 and discount nominal year-end flows | Finance approves the horizon and hurdle rate. Engineering certifies safe extension. |
| Setup at 2%, resale at 45% of existing value and 60% of new price in year three | Allow for commissioning and remaining service potential | Request delivered prices and independent disposal bids by condition. |
| Existing cost growth 8%, new 3% | Test faster ageing costs on older vehicles | Check repair histories and service contracts against comparable duty cycles. |
| New costs 28% below review forecast | Illustrate a possible efficiency and warranty benefit in the absence of quotes | Obtain supplier costs. Drivers C7 blends prior spend into existing costs alone. The 62.25% crossover depends on that asymmetry. |
| Components starts from prior costs excluding credits | Separately test 10% less fuel and 40% less maintenance for new vehicles with equal first-year insurance | Verify mileage, warranty exclusions, premiums and whether credits recur. Stress old repairs by 25% or both fleets’ variable costs by 20% separately. |
| Avoided downtime | Explore 50% avoidance with no assumed monetary benefit at baseline | Check actual lost jobs and incremental cover costs. Exclude expenses already booked. |

Positive benefit equals discounted retain cost less discounted replacement cost. Choices assumes each vehicle can be purchased separately and service coverage is maintained. Reprice the package if a discount or minimum order applies. Historical whole-of-life estimates describe ownership over different lifetimes. Use only future differences for approval.
