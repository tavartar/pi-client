# Pi Client Data Directory

This folder stores structured data used by the Pi client for overlay
rendering, lyrics timing, queue management, and game state previews.

It separates **raw source files** from **processed runtime formats**
to keep data workflows clean, debuggable, and reproducible.

---

## 📁 Subdirectories

| Folder     | Purpose                                         |
|------------|-------------------------------------------------|
| raw/       | Original unprocessed data (e.g. lyrics JSON, timing files, asset metadata) |
| processed/ | Optimized, pre-parsed, or bundled formats for live rendering use |

---

## 🔁 Data Flow


