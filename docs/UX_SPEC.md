# UX Specification

## Primary users
Facility operator, research analyst, and project administrator.

## Dashboard structure
1. Overview: intended purpose, deployment status, and prominent research-only notice.
2. Sensor data: upload CSV, verify required columns, review missing/non-numeric data, and inspect recent readings.
3. Research inference: accept chronological readings, enforce warm-up, display model output only when a validated artifact is installed, and show the model validation summary.

## Interaction principles
- Separate service liveness from model readiness.
- Never use green "safe" styling to imply a real-world safe condition.
- Missing data and unavailable model states must be explicit, not interpreted as Safe.
- Show sensor column names and exact input contract.
- Keep research-only disclaimer visible near outputs.
- Avoid countdown predictions and automatic alarm controls.
- Support readable tables and clear error messages.

## Accessibility
Use descriptive labels, adequate contrast, keyboard-accessible controls, and plain-language explanations. Do not rely on color alone to distinguish risk classes.

## Critical exclusions
No alarm actuation, evacuation automation, suppression controls, or claims of certified detection are included.
