# The Odd Lease

A cosy pixel-art puzzle game for the phone. You are the new tenant at 13 Wickery Lane, and the landlord has vanished. Each night a strange new resident arrives, and you decide which flat they live in. Neighbours affect each other, most traits start hidden, and if too many residents are unhappy the building wakes up.

## Files

| Path | What it is |
| --- | --- |
| `index.html` | The whole game: rules, pixel art, animations and UI in one self-contained page. Open it in a browser to play. |
| `gallery.html` | A gallery of every sprite, animation frame, room overlay and building piece, generated from the game's own code. |
| `tools/build_gallery.py` | Rebuilds `gallery.html` from `index.html` (run after changing any art). |
| `tools/sprite_rle.py` | Helper for hand-drawing 32×32 sprites as run-length rows (`"3.5h2s"`), with mirroring for symmetric sprites. |
| `tools/gemini/convert_sheet.py` | Converts a sheet of AI-generated pixel characters into game sprites: detects the true pixel grid, cuts out the background, builds a clean palette and removes speckles. |
| `tools/gemini/convert_single.py` | Converts one large image into test sprites at 32, 48 and 64 px tall. |
| `art/gemini/` | The Gemini character sheet, its converted sprites, and the redrawn Wynn. |
| `art/reference_house.webp` | The house design the building's slate roof, stonework and windows are based on. |

## How the game is built

Everything is drawn at runtime from text grids, so there are no image files to load:

- **Residents** are 32×32 character grids with a palette (`SPR` in `index.html`). An 8-frame idle animation for each one (`ANIM`) is made by moving, recolouring or squashing parts of the grid, plus a blink frame.
- **Rooms, effects and the building** (odd flats, neighbour effects, event overlays, roof, street, sky) are drawn as pixel art on canvases at startup.
- Residents in the building are scaled by whole numbers on the player's screen, so every pixel stays crisp.

## Running the tools

```
python3 tools/build_gallery.py
python3 tools/gemini/convert_sheet.py art/gemini/gemini_sheet.webp out.json
python3 tools/gemini/convert_single.py some_character.jpg
```

The conversion tools need `pillow`, `numpy` and `scipy`.
