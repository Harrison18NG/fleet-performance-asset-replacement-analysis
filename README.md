# Fleet utilisation and replacement investment

**Should Fleet Services commit €176,831 to replace five vehicles?** Under the November review forecasts, retaining all five costs €47,593 less in present value over three years. Using the previous year's operating spend as the starting point instead makes replacement €28,865 cheaper. I would verify the forecast and inspect the vehicles before requesting capital approval.

[One-page planning paper](reporting/Planning_paper.pdf) · [Allocation analysis](phase_3/02_fleet_utilisation_scan.ipynb) · [Replacement analysis](phase_4/03_replacement_prioritisation.ipynb) · [Download the Excel model](phase_5/outputs/fleet-q7/Fleet_investment.xlsx) · [Data audit and rebuild](phase_2/01_rebuild_vehicle_month.ipynb)

All figures are synthetic. This AI-assisted portfolio case simulates a Performance & Reporting Analyst supporting a Fleet Strategy Specialist. It covers 960 vehicles in eight EMEA countries from June 2025 through November 2026. Financial differences are model estimates. No operational changes or savings were measured.

## The decisions

| Reader | Question | Proposed action |
|---|---|---|
| Operational managers | Where could existing capacity serve more work? | Check dispatch records for V0134 and V0288 first. |
| Fleet Services | Which assets deserve inspection? | Investigate the five vehicles that stayed in the top ten across eight ranking models. |
| Assets Directorate | Would replacement justify the capital? | Reconcile the €26,511.68 gap between last year's costs and the coming year's forecast before committing funds. |

## Monthly performance dashboard

![Monthly Excel dashboard with reporting month and department controls](visuals/07_dashboard.png)

Select a month and department in the [Excel dashboard](phase_5/outputs/fleet-q7/Fleet_investment.xlsx) to compare performance with the prior month. The 65% utilisation and 95% availability benchmarks are illustrative. [Refresh instructions and financial assumptions](reporting/OPERATIONS.md)

## Why the original totals were understated

Two earlier PlotStudio exports of the same synthetic panel were created during AI-assisted exploration. Matching daily transaction dates directly to month-end usage reproduced the omissions. This is a demonstration of a modelling error in the project’s own earlier work. For vehicle 1 in June 2025 the extract showed only €77.64 of insurance. Seven fuel purchases brought the month to €501.19.

![The monthly rebuild linked 117,888 financial postings and 5,155 work orders.](visuals/01_reconciliation.png)

The rebuild resolved asset codes against the register, removed exact retries, mapped events to calendar month-end and aggregated each fact independently. One-to-one joins preserved the vehicle-month grain. An invalid hour reading excluded that observation from utilisation while preserving its valid expenses.

| Measure | Earlier extract | Rebuilt | Outside rebuilt panel |
|---|---:|---:|---:|
| Identifiable vehicle-months | 17,267 | 17,267 | 13 |
| Financial postings | 20,904 | 117,888 | 186 |
| Completed orders | 151 | 5,155 | 10 |
| Signed expenditure | €1,795,997.77 | €13,258,904.76 | €19,714.68 |

The rebuild restored €11,462,906.99 of recorded expenditure to the analysis. All 126 monthly controls balanced after accounting for unresolved records. The unmatched amounts remain outside vehicle-level comparisons. [Source checks](phase_2/outputs/source_quality.csv) · [Monthly controls in cents and counts](phase_2/outputs/monthly_reconciliation.csv) · [Exceptions](phase_2/outputs/exceptions.csv)

## Where should the fleet review assignments?

Across 17,142 eligible months, utilisation was **65.03%** of available hours. Availability was **97.91%** of scheduled hours. Active hours divided by scheduled hours gave **63.67%** productivity. The June–November year-over-year change was just +0.11 percentage points when comparing the same vehicles in the same calendar months.

![Monthly utilisation fell below 60% in both August periods and recovered to about 66%.](visuals/02_utilisation.png)

I screened for utilisation below 55% in at least 60% of a vehicle's valid months, with 12 or more observations. Confirmation required all three recent months and at least two below the threshold. Assignment review also required at least 95% availability both historically and recently, with reconciled downtime.

| Screen | Assignment reviews |
|---|---:|
| Below 45% | 2 |
| Below 55% | 36 |
| Below 60% | 114 |
| Below 55% in at least 70% of months | 22 |

Of 47 persistently low-use vehicles, 39 met recent confirmation. Three required availability checks. The remaining 36 had a combined 3,356.4-hour gap to 65% utilisation during September–November 2026. At an illustrative 25% recovery, that is 839.1 hours. Dispatch must confirm route demand, standby duties and equipment compatibility.

![Threshold changes move the assignment review count from two to 114.](visuals/06_allocation.png)

**V0134 and V0288** appeared under all four screens. Together they accounted for 291.3 hours of the gap. Logistics had the highest review rate (11/190), while Network Maintenance had the largest count (12/312). [Monthly results](phase_3/outputs/monthly_performance.csv) · [Vehicle actions](phase_3/outputs/vehicle_allocation.csv) · [Threshold tests](phase_3/outputs/threshold_sensitivity.csv)

### What the fleet average concealed

![Matched vehicle comparisons across Spanish vehicle classes](visuals/09_segments.png)

Spain moved just −0.07 percentage points across 704 matched vehicle-month pairs. Comparing June–November 2026 with the same months in 2025, van utilisation fell from 62.02% to 45.14% and pickup utilisation rose from 66.31% to 83.19%. Each class contributed 177 matched pairs across 30 vehicles. Availability rose slightly in both groups. Check dispatch logs, load requirements and standby duties before proposing a transfer.

The opposing shifts were built into the simulation. Matching limits changes in fleet composition. It cannot establish that pickups took work from vans. With one depot per country, location effects also cannot be separated. [Country totals](reporting/country.csv) · [Vehicle classes](reporting/matched_segments.csv)

## Where should the workshop investigate first?

![Workshop jobs and costs by system](visuals/08_maintenance.png)

Corrective work made up 2,137 of 5,165 jobs (41.4%) and 78.6% of maintenance spend. Cooling led at €903,604 across 568 jobs and 12,872 recorded hours. Start with repeat repairs and warranty coverage. This ranking measures total burden. Establish exposure per kilometre and asset age before judging failure rates. The [workshop analysis](reporting/maintenance.csv) matches jobs directly to ledger references, including ten orders outside the vehicle-month panel. Each invoice is counted once.

## Which vehicles merit a replacement business case?

I combined the latest asset review with December 2025–November 2026 operating records. Of 960 vehicles, 40 required evidence checks. Among the 920 eligible vehicles, 228 reached or approached an age or mileage threshold. Applying a reliability screen and routing low-use cases to demand review left **110 candidates**.

![Five vehicles stayed in the top ten across eight ranking models.](visuals/03_shortlist.png)

The base model averages five within-class percentile ranks. Higher downtime, non-fuel costs, corrective jobs and forecast cost relative to market value increase priority. Lower market value relative to replacement price also increases priority. I required all five inputs and tested the direction of the resale score.

Downtime and cost ranks correlated at 0.98. I tested alternative weights, fuel inclusion, job definitions, peer groups and a simpler two-signal model. Five vehicles stayed in the top ten across all eight approaches. This group differs from the first five in the base ranking. [Vehicle decisions](phase_4/outputs/vehicle_decisions.csv) · [Ranked queue](phase_4/outputs/replacement_queue.csv) · [Sensitivity tests](phase_4/outputs/sensitivity.csv)

| Asset | Months to planned life | Downtime in hours | Net funding before setup | Replace benefit, forecast | Replace benefit, prior spend |
|---|---:|---:|---:|---:|---:|
| V0614 | −6 | 131 | €33,988.26 | −€11,094 | +€7,355 |
| V0255 | −7 | 100 | €35,077.97 | −€9,378 | −€947 |
| V0529 | −8 | 122 | €40,592.55 | −€12,887 | +€5,780 |
| V0182 | −1 | 137 | €25,452.08 | −€6,877 | +€13,750 |
| V0420 | 4 | 120 | €37,670.70 | −€7,357 | +€2,926 |
| **Five vehicles** | | **610** | **€172,781.56** | **−€47,593** | **+€28,865** |

Positive benefit means replacement costs less. Negative months indicate that planned age has passed. Totals use unrounded amounts. Inspect V0529 for both age and mileage exposure and V0614 for an 85-hour increase in downtime between the two six-month periods.

## The investment decision

The three-year comparison uses equal service through November 2029, a 6% nominal discount rate, 2% commissioning and end-of-year payments. The retained fleet's costs grow 8% annually. Replacement operating costs start 28% below the supplied forecast and grow 3%. Estimated year-three proceeds are 45% of today's market value for existing assets and 60% of purchase price for replacements. These assumptions are illustrative.

![Using prior spending changes the preferred option for four of five vehicles.](visuals/04_investment.png)

- **Cash today.** €202,449 in quotes less €29,667.44 in proceeds plus €4,048.98 in setup gives €176,830.54.
- **Present cost.** Retention totals €111,574.01 and replacement €159,166.98 under the review forecast. The separate whole-of-life schedule estimates missing historical costs and covers unequal service lives. Past costs stay outside the forward decision.
- **Key uncertainty.** The forecast of €42,575.05 is 38.4% below the previous €69,086.73. With the new-vehicle estimate held fixed, the decision flips at 62.25% weight on prior spending. V0255 still favours retention at 100%.
- **Evidence required.** Check repair recurrence, safe service extension, comparable supplier costs and resale offers. With 50% of recorded downtime avoided, an additional €58.38 per lost hour would independently close the base-case gap. Only include disruption costs outside the ledger.

### Could a smaller purchase work?

Under the prior-spend stress test, keeping V0255 and replacing the other four requires **€140,961** now and lowers present cost by **€29,811** against keeping all five. This improves on replacing all five by €947 before rounding. The comparison assumes separate purchases and unchanged unit prices. Under the supplied forecast, keep all five subject to safety clearance.

The prior-spend test raises the cost of existing assets alone. A workload increase could also raise replacement costs. The separate Components sheet estimates costs from fuel, insurance and maintenance. A 25% increase in existing-vehicle maintenance favours replacement by €7,327. A 20% increase in workload for both options favours retention by €11,168. Finance should distinguish recurring faults from higher activity before choosing a scenario.

## How the fleet data fits together

![Four fleet fact tables share vehicle, date, location, team and source dimensions.](visuals/05_star_schema.png)

## Reproduce the analysis

1. For the verified setup, use Python 3.12 with the [tested packages](requirements.txt) and a Jupyter-compatible editor. [See the notebook and Excel checks](VERIFICATION.md). Run from the repository root or each notebook's own directory.
2. Review the [star schema and original requirements](data/DATA_MODEL.md). Both folders ending in `-export` supply the same legacy panel for the audit. Keep their paths intact.
3. Run [Phase 2](phase_2/01_rebuild_vehicle_month.ipynb), [Phase 3](phase_3/02_fleet_utilisation_scan.ipynb) and [Phase 4](phase_4/03_replacement_prioritisation.ipynb) in order. Each refreshes its own output CSVs. Use the optional country selector in Phase 3 to explore a second dimension.
4. Run `python reporting/refresh.py` from the repository root to rebuild the five reporting extracts. Follow the [monthly control procedure](reporting/OPERATIONS.md).
5. Open the [Excel business case](phase_5/outputs/fleet-q7/Fleet_investment.xlsx). Its Evidence tab is a snapshot. Refresh it manually if the five assets or source records change. Test Drivers!C7 at 0%, 62.25% and 100%, then restore 0%. Check the Decision, Sensitivity and Checks tabs.

## Project limitations

- **Synthetic data.** The fleet and its costs are simulated. The results illustrate how to evaluate a decision and cannot establish actual savings.
- **Vehicle use.** Each country has one depot, so country and depot effects cannot be separated. Without dispatch logs and standby requirements, low utilisation alone cannot establish spare capacity.
- **Replacement costs.** The three-year comparison assumes both options can provide the same service. The preferred option changes with repair costs. Inspections, supplier quotes and resale bids are needed before committing funds.
