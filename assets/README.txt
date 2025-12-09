# Pi Client Assets Directory

This folder contains all static **visual resources** required by the
Pi client rendering engine, including fonts, logos, and UI images.

These assets are loaded by:
- The overlay rendering engine (Canvas/WebGL)
- The kiosk-mode HTML UI
- Game overlays and lyric highlighting

---

## 📁 Subdirectories

| Folder     | Purpose                                |
|------------|----------------------------------------|
| fonts/     | `.ttf` or `.woff` files for overlay text rendering |
| images/    | Icons, backgrounds, and game UI elements (PNG/SVG) |

---

## 🧱 Usage Notes

- Fonts are loaded via CSS or canvas APIs at runtime.
- Images may be used as:
  - Background layers
  - Game graphics (BCCC scenes)
  - QR/brand overlays

---

## 🔐 Version Control Notes

- Use `.keep` placeholder files to retain empty directories in Git.
- Do **not** store large or unused assets here — keep lightweight.
- Prefer compressed formats (e.g., `.webp` over `.png` when possible).

---

## 🧪 Testing Overlay Load

After placing assets here, verify:

- Fonts appear in overlay lyrics/rendering
- Images render in assigned game scenes or transitions
- Files are served correctly from `/public/` or local mini-server

---

## 🧼 Clean Asset Policy

Before committing:
- Remove unused or experimental assets
- Run image optimization tools (e.g. `imagemin`, `svgo`)
- Ensure consistent naming conventions (snake_case preferred)

---


