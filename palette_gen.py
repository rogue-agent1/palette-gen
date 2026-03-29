#!/usr/bin/env python3
"""Color palette generator."""
import colorsys

def _shift_hue(r, g, b, degrees):
    h, s, v = colorsys.rgb_to_hsv(r/255, g/255, b/255)
    h = (h + degrees/360) % 1.0
    nr, ng, nb = colorsys.hsv_to_rgb(h, s, v)
    return round(nr*255), round(ng*255), round(nb*255)

def complementary(r, g, b):
    return [_shift_hue(r, g, b, 180)]

def triadic(r, g, b):
    return [_shift_hue(r, g, b, 120), _shift_hue(r, g, b, 240)]

def analogous(r, g, b, angle=30):
    return [_shift_hue(r, g, b, -angle), _shift_hue(r, g, b, angle)]

def split_complementary(r, g, b):
    return [_shift_hue(r, g, b, 150), _shift_hue(r, g, b, 210)]

def monochromatic(r, g, b, steps=5):
    h, s, v = colorsys.rgb_to_hsv(r/255, g/255, b/255)
    palette = []
    for i in range(steps):
        nv = max(0, min(1, v * (0.4 + i * 0.3)))
        nr, ng, nb = colorsys.hsv_to_rgb(h, s, nv)
        palette.append((round(nr*255), round(ng*255), round(nb*255)))
    return palette

def to_hex(r, g, b):
    return f"#{r:02x}{g:02x}{b:02x}"

if __name__ == "__main__":
    import sys
    c = sys.argv[1] if len(sys.argv) > 1 else "#ff6600"
    r, g, b = int(c[1:3],16), int(c[3:5],16), int(c[5:7],16)
    print(f"Base: {c}")
    print(f"Complementary: {to_hex(*complementary(r,g,b)[0])}")
    print(f"Triadic: {[to_hex(*c) for c in triadic(r,g,b)]}")
    print(f"Analogous: {[to_hex(*c) for c in analogous(r,g,b)]}")

def test():
    comp = complementary(255, 0, 0)
    assert len(comp) == 1
    assert comp[0] == (0, 255, 255)  # cyan
    tri = triadic(255, 0, 0)
    assert len(tri) == 2
    ana = analogous(255, 0, 0)
    assert len(ana) == 2
    sc = split_complementary(255, 0, 0)
    assert len(sc) == 2
    mono = monochromatic(255, 0, 0)
    assert len(mono) == 5
    assert all(0 <= c <= 255 for rgb in mono for c in rgb)
    assert to_hex(255, 0, 0) == "#ff0000"
    print("  palette_gen: ALL TESTS PASSED")
