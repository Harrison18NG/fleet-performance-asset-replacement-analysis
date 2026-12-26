# Fleet performance and replacement planning

All figures are synthetic. The supplied role description defines the reporting needs. Geography, fleet composition, local departments, responsibility levels, channels, fields and formulas are design assumptions for this exercise.

## Star schema

Four stars share five conformed dimensions. Each fact carries date_key, location_key, team_key, source_key and vehicle_key. Each dimension filters each fact one-to-many, in one direction. The first column in every CSV is an integer surrogate primary key in the target model. Raw exports deliberately violate key constraints. Resolve these in staging before enabling relationships.

| Dimension | One row per | Attributes and use |
|---|---|---|
| dim_date | calendar day from 1 June 2025 through 30 November 2026 | full_date, year, quarter, month number and name, ISO weekday, month_end_key. Mark full_date as date. Sort month names by month number. |
| dim_location | depot | country_code, country, region, depot. One depot per country limits geographic inference. |
| dim_team | department and responsibility level combination | Field Operations, Network Maintenance, Site Services or Logistics with Crew, Depot or Regional asset allocation. These are fictional operational assignments, separate from report readers. |
| dim_source | originating channel | Telematics and Dispatch log supply usage. Workshop system and Vendor portal supply orders. Fuel card and Finance ledger supply postings. Asset planning register supplies reviews. |
| dim_vehicle | physical asset | asset_code is the stable business identifier. Class, fuel type, age in months and odometer at opening, historical purchase price, planned life and distance limit. Static fleet across the window. |

| Fact and primary key | Target grain and business uniqueness | Date role | Measures and descriptors |
|---|---|---|---|
| fact_usage · usage_key | one vehicle in one calendar month, unique vehicle_key + date_key | month end | scheduled_h, down_h, active_h, distance and distance_unit, closing_km. Downtime repeats the monthly workshop total. |
| fact_work_order · work_key | one completed job per order_ref | completion day | preventive or corrective work_type, affected system, scheduled hours lost. All jobs assigned to one month. |
| fact_cost · cost_key | one ledger or card transaction per posting_ref | posting day | category, signed amount_eur, litres for fuel only, order_ref for maintenance only. Credits reduce spending. |
| fact_review · review_key | one vehicle at each three-month review, unique vehicle_key + date_key | August, November, February and May month ends | age_months, estimated market_eur, forecast_12m_opex_eur and replacement_eur quote. Reviews are successive scenarios. |

The raw date strings period_end, completed_on, posted_on and as_of are reconciliation fields. Use the date dimension for filtering. Group by year-month for cross-fact analysis. Day filters can hide month-end records. Aggregate each fact separately to vehicle and month before combining measures. A flat join would multiply hours by the number of transactions. Use order_ref for reconciliation only. Filter by source within a process because the channels differ by fact.

## Exact ad traceability

Line IDs follow the three supplied paragraphs under About the Role. The quotations below preserve their wording. Table choices are interpretations of the stated processes. The ad gives no physical schema.

| Line | Exact text |
|---|---|
| L1 | Join our Fleet Services team in the Assets Directorate and turn fleet data into insights that support smart, evidence-based decisions. As our Performance & Reporting Analyst, you’ll provide quality fleet performance analysis, reporting and data management services, working under the regular supervision of the Fleet Strategy Specialist. |
| L2 | You’ll collect, validate, analyse and interpret fleet operational, maintenance, utilisation and financial data, identify trends, anomalies, risks and opportunities, and develop and maintain the reports, dashboards and performance measures that guide planning and decision-making. |
| L3 | You’ll also support replacement modelling, utilisation reviews and whole-of-life costing, assist with planning papers, business cases and fleet reviews, and work with Fleet Services colleagues and operational teams to maintain data quality and contribute to continuous improvement. |

| Table | Ad line | Reason for inclusion |
|---|---|---|
| dim_date | L2 | Trends require comparable periods. |
| dim_location | L2 | Operational review by depot. EMEA is a project requirement. |
| dim_team | L3 | Identify the operational team accountable for each asset. |
| dim_source | L2, L3 | Trace validation exceptions to a collection channel. Seven channels are a project requirement. |
| dim_vehicle | L1, L3 | Link asset history to replacement and life costs. |
| fact_usage | L2, L3 | Measure utilisation and available capacity. |
| fact_work_order | L2 | Separate maintenance events and measure downtime. |
| fact_cost | L2, L3 | Track financial postings for operating cost analysis. |
| fact_review | L3 | Preserve dated estimates for replacement business cases. |

## Measures by reader

| Reader | Measures and decisions |
|---|---|
| Fleet Services | Availability = sum(scheduled_h − down_h) / sum(scheduled_h). Utilisation = sum(active_h) / sum(scheduled_h − down_h). Corrective share = corrective jobs / all jobs. Operating spend = sum(signed amount_eur). Maintenance cost per 1,000 km = 1,000 × maintenance spend / km for the same covered vehicle-months. |
| Operational teams | Idle available hours = scheduled − down − active. Jobs per 100 vehicle-months = 100 × jobs / observed vehicle-months. Downtime by system from work orders. Fuel intensity = 100 × litres / km using months with complete fuel and distance coverage. Flag missing readings, odometer reversals and impossible hours by team. |
| Fleet Strategy Specialist | At one review date, flag vehicles reaching planned_life_months or limit_km using age and same-month closing_km. Track unknown status separately. Compare next-year operating estimates by age band. Net replacement funding = replacement_eur − market_eur per candidate. |
| Assets Directorate | Candidate count, total net funding, share of fleet due, rolling operating spend and annual change for matched months. For planning, estimate lifecycle cost = purchase + estimated past running costs + projected remaining running costs − expected disposal value. Disclose historical gaps and sensitivity assumptions in business cases. |
| Reporting analyst and Fleet Services | Duplicate rate = excess rows / raw rows. Unresolved asset rate = unresolved links / distinct records. Review coverage = usable estimates / expected assets. Reconcile job downtime to usage by vehicle-month and maintenance postings to order references. |

Use ratios of sums and return blank for zero denominators. Convert miles to km with factor 1.609344. Sum hours lost from only one fact at a time. Closing odometers and market values are snapshots. Use one as-of date per vehicle. For a simple illustrative lifecycle scenario, estimate pre-window months at the observed monthly cost per vehicle and remaining months at the latest annual forecast divided by 12. Apply an explicitly chosen residual value assumption. Actual lifetime spend, replacement savings and causal explanations cannot be established from this window. All money is synthetic EUR. No exchange rates or employer figures are used.
