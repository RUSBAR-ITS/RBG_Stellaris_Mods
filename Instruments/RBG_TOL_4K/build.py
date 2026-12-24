"""Build native DDS strips and declarations from the project's original vector recipes."""
import argparse
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'docs/RBG_TOL_4K/artwork'))
from icons import SHAPES, paint

PREFIX = 'rbg_tol_4k_'
GFX = 'GFX_' + PREFIX
ASSETS = Path('gfx/rbg_tol_4k')
RESULT = ROOT / 'TMP/RBG_TOL_4K/build'
ANIMATION = {
    'close': 'close_button', 'tabbed': 'outliner_button', 'observer': 'outliner_button',
    **{k: 'button_sort' for k in ('reorder', 'top', 'bottom', 'up', 'down', 'below_last_moved')}
}


def progress(name, width, height=14):
    files = (['gfx/rbg_tol_4k/rbg_tol_4k_' + k + '.dds' for k in ('fill', 'track')]
             if height == 34 else ['gfx/interface/progressbars/outliner_progress_' + k + '.dds'
                                    for k in ('full', 'empty')])
    return f'''	progressbarType = {{
		name = "{GFX}{name}"
		color = {{ 1.0 1.0 1.0 }}
		colorTwo = {{ 1.0 1.0 1.0 }}
		textureFile1 = "{files[0]}"
		textureFile2 = "{files[1]}"
		size = {{ x = {width} y = {height} }}
		effectFile = "gfx/FX/progress.shader"
	}}'''


def row(suffix):
    return f'''	corneredTileSpriteType = {{
		name = "{GFX}row_bg{suffix}"
		textureFile = "gfx/rbg_tol_4k/rbg_tol_4k_row{suffix}.dds"
		noOfFrames = 3
		borderSize = {{ x = 6 y = 6 }}
		effectFile = "gfx/FX/buttonstate_onlydisable.shader"
	}}'''


def sprite(name, count):
    extra = ''
    if name in ANIMATION or name in ('manage_sector', 'settings'):
        extra = '\n\t\teffectFile = "gfx/FX/buttonstate_onlydisable.shader"'
    if name in ANIMATION:
        overlay = ('buttons/close_texture' if name == 'close' else 'fleet_view/standard_button_texture')
        extra += f'''
		animation = {{
			animationmaskfile = "gfx/interface/buttons/{ANIMATION[name]}_mask.dds"
			animationtexturefile = "gfx/interface/{overlay}.dds"
			animationrotation = 180.0
			animationlooping = yes
			animationtime = 12.0
			animationdelay = 0.0
			animationblendmode = "overlay"
			animationtype = "scrolling"
			animationrotationoffset = {{ x = 0.0 y = 0.0 }}
			animationtexturescale = {{ x = 1.0 y = 1.0 }}
			animationframes = {{ 1 2 3 }}
		}}'''
    return f'''	spriteType = {{
		name = "{GFX}{name}"
		textureFile = "{ASSETS.as_posix()}/{PREFIX}{name}.dds"
		noOfFrames = {count}{extra}
	}}'''


def check_strip(strip, name):
    w, h, count = SHAPES[name]
    seen = set()
    for j in range(count):
        frame = strip.crop((w*j, 0, w*(j+1), h))
        tag = (name, j+1)
        bounds = frame.getbbox()
        assert bounds, tag
        if w > 10:
            assert 0 < bounds[0] and bounds[2] < w, tag
        alpha = frame.getchannel('A').point(lambda v: 255 if v >= 50 else 0)
        left, top, right, bottom = alpha.getbbox()
        span = max(right-left, bottom-top)
        if w == 40:
            assert 36 <= span <= 38, tag
        if w == h == 28:
            assert 24 <= span <= 26, tag
        if name == 'station' and j == 1:
            assert (right-left, bottom-top) == (36,19), tag
        if name == 'level':
            ink = frame.getchannel('R').point(lambda v: 255 if v >= 160 else 0)
            assert ink.getbbox()[1::2] == (3,19), tag
        pixels = frame.tobytes()
        assert pixels not in seen, tag
        seen.add(pixels)


def build(dest):
    dest = dest.resolve()
    if not dest.is_relative_to(ROOT / 'TMP/RBG_TOL_4K'):
        raise ValueError('Build into a dedicated TMP/RBG_TOL_4K subdirectory')
    (dest / ASSETS).mkdir(exist_ok=True, parents=True)
    (dest / 'interface').mkdir(exist_ok=True)
    declarations = []
    for suffix, width in [('', 870), ('_wide', 969)]:
        declarations += [row(suffix), progress('progress'+suffix, width, 34)]
    declarations.append(progress('construction', 33))
    for i in range(1, 7):
        declarations.append(progress('parallel_'+str(i), (32-i)//i))
    for name, (w,h,n) in SHAPES.items():
        strip = Image.new('RGBA',(w*n,h))
        for j in range(n):
            strip.paste(paint(name, j+1), (w*j, 0))
        path = dest / ASSETS / (PREFIX+name+'.dds')
        strip.save(path, format='DDS')
        with Image.open(path) as saved:
            assert saved.mode=='RGBA' and saved.tobytes()==strip.tobytes(), path
            check_strip(saved, name)
        declarations.append(sprite(name, n))
    source = 'spriteTypes = {\n' + '\n\n'.join(declarations) + '\n}\n'
    (dest/'interface/rbg_tol_4k_outliner.gfx').write_bytes(source.encode('utf-8'))
    print(f'{len(SHAPES)} strips, {sum(n for _,_,n in SHAPES.values())} frames, {len(declarations)} GFX declarations')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=RESULT)
    build(parser.parse_args().output)
