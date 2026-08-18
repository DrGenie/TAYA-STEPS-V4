# TAYA-STEPS prototype v4.0

TAYA-STEPS is a static browser-based research prototype for configuring early anxiety support access and engagement pathways for adolescents aged 12 to 15 years.

## Quick deployment

The deployment file is self-contained. It does not require a build process, package manager, external JavaScript library or runtime data request.

Option 1: GitHub Pages from repository root
1. Upload the repository contents.
2. In GitHub, open Settings > Pages.
3. Choose Deploy from a branch.
4. Select the main branch and /(root).
5. Save.

Option 2: GitHub Pages from /docs
1. Upload the repository contents.
2. In Settings > Pages choose the main branch and /docs.
3. Save.

Both root/index.html and docs/index.html contain the complete working tool.

## Prototype boundary

The DCE coefficients and predictions are simulated. They are not TAYA Study 2 findings. Published evidence informs candidate service dimensions and methods only. The future production model will replace the simulated adolescent and parent/carer models with the registered Study 2 estimates.

## Main functions

- Six-step guided pathway configuration
- Separate youth acceptance and parent/carer endorsement predictions
- Editable workforce and direct-cost assumptions
- Professional-hours and FTE capacity assessment
- Interactive SVG charts
- Save and compare up to six pathways in local browser storage
- CSV export
- Shareable pathway URL
- Keyboard-accessible tabs and option controls
- Mobile layout with a fixed action bar and horizontally scrollable tabs
- Bottom-right action notifications

## Files

- index.html: self-contained production prototype
- assets/styles.css: readable source stylesheet
- assets/app.js: readable source JavaScript
- data/model.json: simulated fitted model and covariance matrices
- data-raw/simulate_demo_data.py: reproducible simulation source
- METHOD.md: modelling and translation notes
- EVIDENCE.md: evidence boundary and references
- DEPLOYMENT.md: deployment instructions
- ACCESSIBILITY.md: accessibility implementation notes

Independent research prototype. Not an Australian Government service.
