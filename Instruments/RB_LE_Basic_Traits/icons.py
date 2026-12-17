"""Assemble the vanilla GUI layers into inline text icons."""
import io
import itertools
import re
from functools import cache

from PIL import Image, ImageChops

from vanilla import Assignment, Block, Scalar, layers, nodes


class TraitIcons:
    def __init__(self, game, files, size=24):
        self.game = game
        self.files = files
        self.size = size
        self.sprites = {}
        for path in [*game.files("interface/icons/traits"), "interface/leaders.gfx"]:
            for group in game.nodes(path):
                if not isinstance(group, Assignment) or group.key.text.lower() != "spritetypes":
                    continue
                for sprite in group.value.items:
                    if not isinstance(sprite, Assignment) or not isinstance(sprite.value, Block):
                        continue
                    data = {n.key.text.lower(): n.value.text for n in sprite.value.items
                            if isinstance(n, Assignment) and isinstance(n.value, Scalar)}
                    if "name" in data:
                        self.sprites[data["name"]] = data
        self.colors = {}
        for path in game.files("common/named_colors"):
            for entry in game.nodes(path):
                for field in entry.value.items:
                    if field.key.text == "color":
                        self.colors[entry.key.text] = tuple(int(v.text) for v in field.value.items)
        self.composites = {}
        self.registry = []

    @cache
    def texture(self, name, tint):
        desc = {"texturefile": name} if name.endswith(".dds") else self.sprites[name]
        frame = int(desc.get("default_frame", 1))
        if "sprite_sheet_sprite_type" in desc:
            desc = self.sprites[desc["sprite_sheet_sprite_type"]]
        with Image.open(self.game.assets / desc["texturefile"]) as image:
            img = image.convert("RGBA")
        count = int(desc.get("noofframes", 1))
        if count > 1:
            width = img.width // count
            img = img.crop(((frame-1)*width, 0, frame*width, img.height))
        if tint:
            img = ImageChops.multiply(img, Image.new("RGBA", img.size, self.colors[tint]))
        return img

    def composite(self, stack, name):
        if stack in self.composites:
            return self.composites[stack]
        # Native layers share a center, with clipping disabled on the 34x32 widget.
        canvas = Image.new("RGBA", (40, 40))
        for sprite, tint in stack:
            img = self.texture(sprite, tint)
            canvas.alpha_composite(img, ((40-img.width)//2, (40-img.height)//2))
        img = canvas.resize((self.size, self.size), Image.Resampling.LANCZOS)
        assert img.getbbox(), name
        stream = io.BytesIO()
        img.save(stream, format="DDS")
        path = f"gfx/interface/icons/rb_le_traits/{name}.dds"
        self.files[path] = stream.getvalue()
        self.registry.append(f'\tspriteType = {{ name = "GFX_text_{name}" texturefile = "{path}" }}')
        self.composites[stack] = name
        return name

    def variants(self, key, definition):
        stack = layers(definition, self.game)
        # The three mutually exclusive subclass layers are GUI sizes of the same emblem.
        if all(sprite.startswith("GFX_leader_subclass_") for sprite, _, _ in stack):
            small, = [(sprite, tint) for sprite, tint, _ in stack if sprite.endswith("_small")]
            return [(self.composite((small,), f"rb_le_icon_{key}_0"), [])]
        tests = list(dict.fromkeys(test for _, _, test in stack if test))
        variants = []
        for index, flags in enumerate(itertools.product((False, True), repeat=len(tests))):
            enabled = {test for test, flag in zip(tests, flags) if flag}
            composite = tuple((name, color) for name, color, test in stack if not test or test in enabled)
            variants.append((self.composite(composite, f"rb_le_icon_{key}_{index}"),
                             [test for test in tests if test in enabled]))
        # Text lookup is first match. Test supersets before their subsets.
        return sorted(variants, key=lambda v: -len(v[1]))
