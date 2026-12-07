# Verify a visual contract

Capture the trusted baseline and relevant states before changing the implementation. Keep the baseline independent. Compare actual output with an agreed tolerance and inspect differences; do not change the baseline to make the result pass. Name platforms and uncovered states.


Keep viewport, scale, fonts, data, input state and rendering environment comparable. Capture the baseline before the change for all relevant states. Compare image differences with a stated tolerance and inspect the deltas. Do not change the baseline or test harness merely to pass. Report states not captured or differences attributable to environmental noise.
