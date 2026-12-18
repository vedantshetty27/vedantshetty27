# Repository Guidelines

## Project Structure

`README.md` is the GitHub profile. `DESIGN.md` records palette, layout, and accessibility decisions. `scripts/build_graphics.py` generates every SVG in `assets/banners/`.

## Preview and Validation

To change a graphic, install `fonttools`, download the variable Archivo font from Google Fonts, and run `python scripts/build_graphics.py path/to/Archivo.ttf`. Preview the README with a GitHub Markdown renderer and inspect changed SVGs in a browser at desktop and mobile widths. Check light and dark themes, alt text, and every link. Compare any new public claims with their sources.

## Style and Naming

Use four spaces for Python and two spaces for SVG. Name assets in lowercase kebab-case. Keep SVGs self-contained with a viewBox, local definitions, and system fonts. Write profile content as Markdown so readers can navigate the headings and read the text on small screens.

## Commits and Pull Requests

Use short, imperative subjects such as `docs: update featured projects`. Summarize changes and validation in the pull request, link supporting sources or issues where relevant, and attach desktop and mobile previews for visual changes.
