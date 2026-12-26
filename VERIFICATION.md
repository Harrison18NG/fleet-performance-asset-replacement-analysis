# Fleet portfolio verification

## Clean notebook rerun

A fresh temporary workspace started with nine source CSVs and two earlier input extracts. The test cleared stored notebook outputs in memory, validated the notebook structure before and after execution, and ran each notebook in a separate local Jupyter kernel, in order. No previously generated output CSVs were copied to the test workspace.

| Notebook | Executed code cells | Rebuilt CSVs | Key evidence |
|---|---:|---:|---|
| Phase 2 | 10 | 4 | 17,267 vehicle-months, 126 control rows, 749 exception rows |
| Phase 3 | 11 | 4 | 18 monthly results, 960 asset decisions, four threshold scenarios |
| Phase 4 | 11 | 5 | 960 vehicle decisions, 110 assessment candidates, eight scoring scenarios |

All 13 tables agreed with their saved counterparts. The test compared every row and column in order with pandas assert_frame_equal, allowing equivalent parsed types, absolute tolerance 1e-7 and relative tolerance 1e-10. This verifies the default run. The optional country selector stayed blank. The independent run used Python 3.12.16 and the packages in requirements.txt.

## Microsoft Excel 16.0

A separate hidden Excel instance opened a temporary workbook copy read-only and performed a full recalculation. Each scenario changed a single input in memory. Excel closed the copy without saving. All eight Checks statuses returned OK and all twelve worksheets were free of formula errors in their working ranges.

| Test | Recalculated result |
|---|---:|
| Base three-year retained cost | €111,574.01 |
| Base three-year replacement cost | €159,166.98 |
| Initial funding including setup | €176,830.54 |
| Replacement benefit at zero trailing-cost weight | −€47,592.97 |
| Drivers C7 at 100% | +€28,864.71 |
| C7 at the unrounded break-even weight of 62.247467% | €0.00 |
| C16 at the unrounded break-even rate of €58.377038 per hour | €0.00 |
| C13 at 50% replacement resale | −€64,590.98 |
| Original inputs restored | −€47,592.97 |

The earlier published-style figures are rounded. Enter the exact results from Sensitivity H24 and H23 to reproduce zero. The supplied costs are synthetic and the investment conclusion depends on the selected assumptions.

## Reporting release

Excel recalculation covered all 90 month and department selections. The four-vehicle option under prior spend required €140,960.87 and returned a €29,811.31 advantage against retaining five. Components returned replacement benefits of −€23,558.15 at baseline, +€7,327.37 with higher maintenance on existing vehicles and −€11,168.00 with higher workload on both fleets.

The reporting script checks unique vehicle-months, departmental expenditure, matched sample counts, job-to-ledger references and five asset cost totals. These checks establish arithmetic consistency. They cannot validate supplier prices or repair recurrence.
