# Deployment

TAYA-STEPS v4.0 is designed for simple static deployment.

## Recommended GitHub Pages setup

Use either repository root or /docs as the publishing source. The index file is self-contained, so CSS, JavaScript and the simulated model needed for the working planner are embedded directly in the page. This avoids path problems when the site is published under a project subdirectory.

### Root deployment

Settings > Pages > Deploy from a branch > main > /(root)

### Docs deployment

Settings > Pages > Deploy from a branch > main > /docs

## Custom domain subdirectory

If another site routes a path such as /TAYA-STEPS-V4/ to the published directory, the interactive planner still works because the deployment page does not depend on runtime asset loading.

## Updating after Study 2

Do not manually edit coefficients in the interface. Replace the model artefact and rebuild the self-contained deployment file using the registered Study 2 model specification.
