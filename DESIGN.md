# Profile Design

The header is a working hex dump. The violet bytes form the Monarch crown and decode to a message, so the decoration is also a small CTF challenge. A solid violet panel carries the track record.

## Palette

| Value | Role |
| --- | --- |
| `#0B0D14` | Header surface |
| `#6D28D9` | Crown bytes and record panel |
| `#F1F5F9` | Name |
| `#B4BCD0` | Supporting text |
| `#6F7690` | Plain bytes |

## Rules

- Both graphics keep their own dark surfaces in light and dark GitHub themes.
- Each graphic has a desktop and a mobile layout, switched at 600 pixels with `<picture>`.
- Lettering is Archivo, converted to outlines. Only the hex bytes use a system monospace font.
- Keep the graphics static, so the crown is always complete.
- Repeat every fact shown in a graphic in its alt text or in the Markdown.

Edit `scripts/build_graphics.py`, never the generated SVGs. The message must have exactly one byte per crown cell; the script checks this.
