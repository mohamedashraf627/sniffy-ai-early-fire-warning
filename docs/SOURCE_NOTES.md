# Source Notes

Grounded in the supplied Sniffy_Project_Explained analysis:
- 62,630 rows across five sessions.
- Two pairs of sessions were duplicates across 11 of 12 channels, differing in temperature.
- After grouping duplicates there were three independent recording groups.
- High same/near-environment metrics did not transfer to held-out recording groups; best held-out Macro-F1 was approximately 0.102 and Pre-fire recall was near zero.
- Seconds-to-fire regression overfit and is not appropriate for countdowns.
- Live feature generation requires the documented 12 sensor channels, 1 Hz sequential readings, and 120-reading warm-up (first live prediction after 121 readings).
- Pre-fire source label was based on a 15-minute heuristic rather than independently verified physical precursor evidence.

The source CSV was not provided as a separate file in the deployment task. Do not fabricate missing metrics or claim the model was retrained.
