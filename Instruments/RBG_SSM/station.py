"""Build the local Proper 4K UI test sheets with a separate SSM station frame."""
from math import sqrt
from pathlib import Path
from struct import pack_into, unpack_from

from sources import PROFILE, WORK_4K, fields, one, source

SIZES = {"medium": (58, 65), "small": (43, 49)}
AXES = ((0, -1), (sqrt(3)/2, .5), (-sqrt(3)/2, .5))


def silhouette(x, y):
    # Concept 02. A hexagonal hub, three arms, beveled docks and a split ring.
    if abs(x) <= .13 and abs(y) + abs(x)/sqrt(3) <= .15:
        return True
    ring = .25**2 <= x*x + y*y <= .32**2
    for dx, dy in AXES:
        along, side = x*dx + y*dy, abs(x*dy - y*dx)
        if 0 <= along <= .4 and side <= .039:
            return True
        if .34 <= along <= .49 and side <= min(.128, .04+(along-.34)*1.5, .57-along):
            return True
        if along > 0 and side < .085:
            ring = False
    return ring


def station_frame(width, height):
    samples = 8
    pixels = bytearray()
    for row in range(height):
        for col in range(width):
            coverage = sum(silhouette((col+(i+.5)/samples)/width-.5,
                                      (row+(j+.5)/samples-height/2)/width-.065)
                           for i in range(samples) for j in range(samples))
            pixels.extend((255, 255, 255, round(255*coverage/samples**2)))
    return bytes(pixels)


def sheets():
    root = Path(PROFILE["proper_4k"])
    _, data = source(PROFILE["sprites"], root=root, work=WORK_4K/"proper_4k")
    sprites = {fields(s).get("name"): fields(s) for s in one(data, "spriteTypes")[3][1]}
    for name, index in (("GFX_ship_class_conduit", 61), ("GFX_galactic_hall_relocate", 22)):
        sprite = sprites[name]
        if (sprite["sprite_sheet_sprite_type"], sprite["default_frame"]) != ("GFX_ship_class_medium", str(index)):
            raise ValueError(f"Unexpected sprite reference: {name}")
    for size, (width, height) in SIZES.items():
        key = "GFX_ship_class_"+size
        sprite = sprites[key]
        data = (root/sprite["texturefile"]).read_bytes()
        if (sprite["noofframes"] != "70" or data[:4] != b"DDS " or len(data) != 128+width*70*height*4
                or unpack_from("<5I", data, 12) != (height, width*70, width*70*4, 1, 1)
                or unpack_from("<8I", data, 76) != (32, 65, 0, 32, 0xff0000, 0xff00, 0xff, 0xff000000)):
            raise ValueError(f"Unsupported Proper 4K UI sheet: {key}")
        yield key, f"gfx/interface/icons/rbg_ssm_4k_classes_{size}.dds", width, height, data


def build(out, write):
    sprites = []
    for key, path, width, height, data in sheets():
        frame = station_frame(width, height)
        pitch = width*4
        result = bytearray(data[:128])
        pack_into("<II", result, 16, width*71, pitch*71)
        for y in range(height):
            start = 128+y*pitch*70
            result.extend(data[start:start+pitch*70])
            result.extend(frame[y*pitch:(y+1)*pitch])
        target = out/path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(result)
        sprites.append(f'\tspriteType = {{ name = "{key}" textureFile = "{path}" noOfFrames = 71 }}')
    write("interface/zz_rbg_ssm_4k_ship_classes.gfx", "spriteTypes = {\n"+"\n".join(sprites)+"\n}\n")
