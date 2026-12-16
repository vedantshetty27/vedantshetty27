# Shadow Monarch Design System

![Angular Monarch crown](assets/icons/monarch-sigil.svg)

The profile leads with Vedant Shetty’s professional identity. The interface takes cues from Solo Leveling through the angular crown, translucent panels, and quiet status signals. Original geometry carries the visual identity across the hero, the section rails, and the ARISE footer.

## Palette

| Token | Value | Role |
| --- | --- | --- |
| Void Black | `#08090D` | Canvas and negative space |
| Shadow | `#15121F` | Panel surfaces |
| Monarch Purple | `#7C3AED` | Crown, glows, and framing |
| System Blue | `#38BDF8` | Status signals and technical accents |
| Silver | `#E2E8F0` | Primary text and high-contrast lines |

Use a system monospace stack inside the SVGs. GitHub controls the typography of the README. Reserve saturated purple for geometry and use silver for critical labels.

## Composition and motion

- The hero uses an 880 × 352 viewBox, a left-aligned wordmark, and an asymmetric technical grid around the crown. The clipped corners and rail details recur in smaller assets.
- Section rails are 880 × 28 and contain no text. The associated Markdown headings provide navigation and accessible labels.
- Initialization and ARISE use a single opacity transition on decorative accents. The static composition remains readable when animation is unavailable. The SVG stylesheet honors `prefers-reduced-motion`.
- Scale graphics through their viewBoxes and keep body copy in Markdown. Check the banner and metrics panel at roughly 320 CSS pixels wide, along with both GitHub themes.

## Production assets

Keep each SVG self-contained. Use local fragment references for gradients and patterns. Keep typography local to the browser and avoid scripts, embedded HTML, and external resources. Give informative images Markdown alt text and use empty alt text for decorative rails.

Maintain the metrics panel in `scripts/update_metrics.py`. Its source is the [GitHub public repositories endpoint](https://docs.github.com/en/rest/repos/repos#list-repositories-for-a-user). The checked-in pending state uses em dashes until the first successful refresh. The SVG exposes the counts in its own title and description when opened directly.
