# STMPD light box

Two 250 mm laser-cut MDF cubes with the STMPD RCRDS logo cut into every face,
lit from inside. Made for the STMPD RCRDS 10-year label night, where they sat
at either end of the DJ table.

![one box, glowing](previews/glowing.jpg)

The story: [milind.dev/blog/stmpd-light-box](https://milind.dev/blog/stmpd-light-box/)

## Files

| file | what it is |
| --- | --- |
| [`cut/one-box.dxf`](cut/one-box.dxf) | all five faces of one box (four walls + a base), ready for the laser |
| [`cut/sheet-three-boxes.dxf`](cut/sheet-three-boxes.dxf) | fifteen faces nested on one ~1000 × 1155 mm sheet: three boxes |
| [`logo/stmpd-5mm.svg`](logo/stmpd-5mm.svg) | the logo with 5 mm strips, which is what got cut |
| [`logo/stmpd-original.svg`](logo/stmpd-original.svg) | the logo as it came, with ~2.5 mm strips (too thin for MDF) |
| [`source/stmpd-light-box.ai`](source/stmpd-light-box.ai) | the Illustrator layout |
| [`source/makercase-box-250mm-5mm.svg`](source/makercase-box-250mm-5mm.svg) | the plain finger-jointed box from [MakerCase](https://www.makercase.com/) |
| [`source/*-3-sided.dxf`](source/) | the files as first cut, with a slot on only one edge of each wall |
| [`source/make-4-sided.py`](source/make-4-sided.py) | adds the missing slot, turning the 3-sided files into the ones in `cut/` |

![one box, flat](previews/one-box.png)

## Cutting it

- **Material:** 5 mm MDF. The finger joints are sized for 5 mm, so other
  thicknesses need the box regenerated.
- **Size:** each face is 250 × 250 mm, the logo cut-out on it 155 × 175 mm.
- **Open top:** the box has four walls and a base. Every wall now has a slot on
  both its top and bottom edge, so it fits either way up.
After cutting: spray the panels black, put a white sheet behind each face to
spread the light, assemble, and put a light inside.

## Lights

The box is only a shell. Any light you can put inside works, and a light that
already speaks DMX is the easy route.

The boxes at the label night each held a Philips WiZ bulb, driven over DMX by
[wiz-dmx](https://github.com/milindmadhukar/wiz-dmx), a bridge that makes WiZ
bulbs look like ordinary Art-Net / sACN fixtures.

## Licence

The cut files, script and layout are free to use for your own builds. The
STMPD RCRDS logo belongs to STMPD RCRDS: this is fan work, so please don't sell
anything made with it.
