# Repository Guidelines

## Project Structure

`README.md` is the GitHub profile. `DESIGN.md` records palette, layout, and accessibility decisions. Original SVGs live in `assets/banners/`, `assets/sections/`, `assets/animations/`, and `assets/icons/`. The generator in `scripts/update_metrics.py` owns `assets/sections/system-metrics.svg`. The refresh workflow lives in `.github/workflows/update-metrics.yml`.

## Preview and Validation

There is no build step. Preview the README with a GitHub Markdown renderer and inspect changed SVGs in a browser at desktop and mobile widths. Check light and dark themes, reduced motion, alt text, and every relative link. Compare any new public claims with their sources.

Use Python 3.10 or later and run these commands from the root. Use a scratch output path when previewing.

```sh
python scripts/update_metrics.py --pending --output preview.svg
python scripts/update_metrics.py --user vedantshetty27 --output preview.svg
```

The first command renders the offline placeholder. The second tests the live GitHub API. Use `actionlint .github/workflows/update-metrics.yml` if actionlint is available. There is no dedicated test runner or coverage target.

## Style and Naming

Use four spaces for Python and two spaces for SVG and YAML. Name assets in lowercase kebab-case and Python files in snake_case. Keep SVGs self-contained with a viewBox, local definitions, and system fonts. Write profile content as Markdown so readers can navigate the headings and read the text on small screens.

## Metrics Maintenance

Run **Update public profile metrics** manually after publishing the public `vedantshetty27/vedantshetty27` repository. The Monday schedule checks the default branch. The workflow commits only changed metrics, using its repository-scoped token. If branch protection rejects the push, submit a generated update through the normal review process. Keep the API request limited to public data.

## Commits and Pull Requests

Use short, imperative subjects such as `docs: update featured projects`. Summarize changes and validation in the pull request, link supporting sources or issues where relevant, and attach desktop and mobile previews for visual changes.
