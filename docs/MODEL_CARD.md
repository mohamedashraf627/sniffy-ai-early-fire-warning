# Sniffy Model Card

## Intended use
Academic exploration of environmental sensor patterns and research into a four-stage taxonomy: Safe, Elevated, Pre-fire, Fire. The model is not intended for life-safety decisions, automatic alarm actuation, evacuation control, or replacement of certified equipment.

## Dataset evidence
The supplied analysis reported 62,630 readings across five sessions. Sessions 1 and 2 were exact duplicates in 11 of 12 sensor channels; sessions 0 and 4 had the same issue. Grouping duplicates leaves only three independent recording groups. Same/near-environment evaluation appeared strong, but Leave-One-Group-Out validation on unseen groups was very weak (best Macro-F1 approximately 0.102, with near-zero Pre-fire recall). The source's pre-fire target was a fixed 15-minute heuristic before an alarm event, not a verified physical precursor.

## Model limitations
- Three independent groups are insufficient to establish generalization across buildings, devices, seasons, or sensor placement.
- A large row count does not compensate for a small number of independent environments.
- Missing or non-numeric sensor readings block inference; they must never imply Safe.
- No reliable seconds-to-fire estimate is supported; the source regression overfit substantially.
- Confidence values, when present, are model scores, not calibrated probabilities of safety.

## Validation gate
Training uses Leave-One-Recording-Group-Out. It requires at least five independent groups, Macro-F1 >= 0.80, Fire recall >= 0.99, and Pre-fire recall >= 0.80 before writing an artifact. These are internal research gates, not certification or a substitute for an independent safety case. The source dataset's three-group finding is expected to fail the group-count gate.

## Inputs
Twelve columns: Temperature[C], Humidity[%], TVOC[ppb], eCO2[ppm], Raw H2, Raw Ethanol, Pressure[hPa], PM1.0, PM2.5, NC0.5, NC1.0, NC2.5. For live inference, provide at least 121 chronological observations at approximately 1 Hz (120-observation rolling warm-up plus the current observation).

## Deployment status
The original CSV and a validated model artifact were not supplied with this project deployment. The application can start in demo mode; prediction remains unavailable until a suitable prepared dataset has passed the group validation gate.

## Safety statement
Never use Sniffy to replace, delay, suppress, or override certified fire alarms, smoke detectors, evacuation instructions, or emergency response. This prototype is not certified or approved for real-world fire protection.
