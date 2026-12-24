# The Cool Christian

Christian clothing brand. The wearer is a walking billboard: the outfit shares the message.

- **Belief:** unashamed. Not conformed to this world, but transformed by the renewing of the mind (Romans 12:2).
- **Audience:** Gen Z up to under 40.
- **Feel:** minimalist, mature, intentional. Led by the logomark; the full name is only support. Must work across all merch and grow into a design system.

## Logomarks (round three, awaiting a choice)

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
