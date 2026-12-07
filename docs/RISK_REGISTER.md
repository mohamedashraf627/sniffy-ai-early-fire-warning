# Risk Register

| Risk | Evidence / impact | Mitigation |
|---|---|---|
| Poor generalization | Only three independent recording groups; held-out Macro-F1 about 0.102 | Block deployment artifact; collect independent sites and sessions |
| Pre-fire label validity | Fixed 15-minute heuristic, not physically verified | Define labels with domain experts and prospective evidence |
| False negative | Could create dangerous false reassurance | Research-only UI; never replace certified alarms |
| Sensor quality | Missing or drifting data can corrupt output | Validate schema, numeric values, calibration and device health |
| Overfitting | Remaining-seconds regression overfit substantially | Do not provide countdown; group-based evaluation |
| Public repository exposure | Raw readings or secrets could leak | Exclude raw data and credentials from source control |
| Cloud availability | Free services may sleep or restart | Demo-only; independent certified alarms remain authoritative |
