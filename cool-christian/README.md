# The Cool Christian

Christian clothing brand. The wearer is a walking billboard: the outfit shares the message.

- **Belief:** unashamed. Not conformed to this world, but transformed by the renewing of the mind (Romans 12:2).
- **Audience:** Gen Z up to under 40.
- **Feel:** bold, playful, intentional. Led by the logomark; the full name is only support. Must work across all merch and grow into a design system.

## Brand (current)

Everything built on the chosen logo, Stone, is in `brand/`:

| Path | What |
| --- | --- |
| `brand/The Cool Christian brand guideline.pdf` | The 23-page guideline |
| `brand/brand-board.png` | The one-page overview |
| `brand/logo`, `brand/mark`, `brand/pattern` | SVG files in brand colours |
| `brand/fonts` | TCC Stone, our own headline font (TTF to install, WOFF2 for web) |
| `brand/social` | Six post designs, 1080 x 1350 |
| `brand/mockups` | Computer-made mockups. The people are AI-made stand-ins, not real models. |
| `brand/source` | Scripts that draw all of it (`alphabet.py` font, `boards.py` pages, `export.py` files and design system, `bl.py` and `tex.py` 3D mockups) |

CMYK values are approximate until proofed. No trademark check has been done.

## Logos (round six, Stone chosen)

The Solid wordmark from round five was chosen. Each option hides a picture in its letters, which lifts out as the logo mark.

| Folder | Idea |
| --- | --- |
| `logos/round-six/fish` | The opening of the C is a fish, the early Christians' secret sign. |
| `logos/round-six/stone` | The first O is the empty tomb, the second is the stone rolled away. |
| `logos/round-six/apart` | An O in four pieces: the gaps make a cross, one piece is a different colour. |

Each folder has `logo-*` (full name) and `mark-*` (mark alone). Letters are in `source/letters.py`, pictures in `source/marks.py`.
No trademark check has been done.

## Logos (round five, Solid chosen)

Solid lettering built from blocks and quarter circles: hairline gaps, counters shrunk to a dot and a slit. One alphabet across all three.

| Folder | Idea |
| --- | --- |
| `logos/round-five/solid` | The full name as one block, with a small "The" on its shoulder. |
| `logos/round-five/tcc` | The t is a cross, tucked against two solid Cs. |
| `logos/round-five/tiles` | CO over OL: the space between the four letters is the cross. Also comes with "christian" underneath. |

Colours are in `source/palette.py`. The letters are drawn in `source/marks.py`; only the small "The" uses a font (Hanken Grotesk, SIL OFL).
No trademark check has been done.

## Logos (round four, superseded)

Direction from the latest references: custom lettering that is the logo, one stroke weight, letters locked together, bold red, marbled print.
All letters are drawn from strokes in `source/lettering.py`; no font is used.

| Folder | Idea |
| --- | --- |
| `logos/round-four/inline` | Full name: COOL in double lines locked onto CHRISTIAN, the T reaching over its neighbours. |
| `logos/round-four/roof` | tcc: the bar of the t (a cross) runs on as a roof over both Cs. |
| `logos/round-four/flow` | A marbled disc whose lines move around a hidden cross. Also the brand print. |

They are designed to work as one family. To rebuild, see `logos/round-four/source` (also needs scikit-image). No trademark check has been done.

## Logomarks (round three, superseded)

Direction: a fashion brand for the world, not a church. The mark works first as a gesture; the faith sits underneath.

| Folder | Idea |
| --- | --- |
| `logos/round-three/shift` | A cross cut in half at speed, one half moved on. |
| `logos/round-three/step` | An italic t that is also a leg mid-stride: the walking billboard. |
| `logos/round-three/break` | A whole circle cut by a cross and knocked out of line: not conformed. |

To rebuild, see `logos/round-three/source` (needs fonttools, brotli, shapely, numpy, scipy, pillow).
The name is set in Hanken Grotesk (SIL OFL). No trademark check has been done.

## Logomarks (round two, rejected: too church)

| Folder | Idea |
| --- | --- |
| `logos/round-two/set-apart` | Four tiles whose gaps form a cross. Three conform, one is transformed. |
| `logos/round-two/woven` | A cross made of threads passing over and under: faith woven into what you wear. |
| `logos/round-two/sent` | A cross inside two Cs, its arm running out past both: the message going out. |

Each folder has SVG and transparent PNG files. To rebuild, see `logos/round-two/source`
(`build.py` for logos and boards, `fabric.py` for fabric renders; needs fonttools, brotli, shapely, numpy, scipy, pillow).
The name is set in Hanken Grotesk (SIL OFL). No trademark check has been done.

## Logo options (round one, rejected: too playful)

| Folder | Idea |
| --- | --- |
| `logos/option-a-shades` | A smiling face whose shades sit around a cross. "oo" in cool becomes the shades. |
| `logos/option-b-the-cut` | Hand-built lettering, with one tall cross as the T in Christian rising through Cool. |
| `logos/option-c-walking-tee` | A T-shirt out walking on its own, cross on its chest. |

Each folder has SVG (vector, for printers) and transparent PNG files. To rebuild the SVGs, run
`python3 build.py <folder-for-boards>` in `logos/source` (needs fonttools, brotli, shapely, numpy).

Options A and C start from the open-licence (SIL OFL) typefaces Unbounded and Bagel Fat One, then modified. Option B is drawn from scratch.
