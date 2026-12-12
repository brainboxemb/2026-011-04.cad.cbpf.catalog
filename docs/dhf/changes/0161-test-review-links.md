# Change 0161 — Link TEST reviews to their CI attempt

Refs #453 / Change 0160. The model detail page reports build and verification separately but does not link to the run that produced the result. Use the existing trusted `review_run` identity from the published build plan to expose the exact GitHub Actions run and attempt on reviewed variants, including failed builds. Old TEST pages without run metadata remain valid. DEV and MAIN presentation is unchanged. No change to publication authorization, model geometry, verification or merge requirements.

## Verification

Check current, stale and unavailable preview pages with an exact attempt link; reject a missing or incorrect link when the published plan records a review run. Retain the existing legacy and permanent page checks. Update the CI manual to distinguish the CAD build, verification and review publication outcomes. Rollback: revert this presentation-only change.
