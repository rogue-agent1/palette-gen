#!/usr/bin/env python3
"""Color palette generator. Zero dependencies."""
import math, sys

def _hsl_to_rgb(h, s, l):
    s, l = s/100, l/100
    if s == 0: v = round(l*255); return (v, v, v)
    def f(p, q, t):
        if t < 0: t += 1
        if t > 1: t -= 1
        if t < 1/6: return p + (q-p)*6*t
        if t < 1/2: return q
        if t < 2/3: return p + (q-p)*(2/3-t)*6
        return p
    q = l*(1+s) if l < 0.5 else l+s-l*s
    p = 2*l - q
    return tuple(round(f(p, q, h/360+x)*255) for x in (1/3, 0, -1/3))

def _rgb_to_hex(r, g, b):
    return f"#{r:02x}{g:02x}{b:02x}"

def complementary(h, s=70, l=50):
    return [_rgb_to_hex(*_hsl_to_rgb(h, s, l)), _rgb_to_hex(*_hsl_to_rgb((h+180)%360, s, l))]

def triadic(h, s=70, l=50):
    return [_rgb_to_hex(*_hsl_to_rgb((h+i*120)%360, s, l)) for i in range(3)]

def analogous(h, s=70, l=50, spread=30):
    return [_rgb_to_hex(*_hsl_to_rgb((h+i*spread)%360, s, l)) for i in range(-2, 3)]

def monochromatic(h, s=70, count=5):
    step = 80 // count
    return [_rgb_to_hex(*_hsl_to_rgb(h, s, 20 + i*step)) for i in range(count)]

def split_complementary(h, s=70, l=50):
    return [_rgb_to_hex(*_hsl_to_rgb(h, s, l)),
            _rgb_to_hex(*_hsl_to_rgb((h+150)%360, s, l)),
            _rgb_to_hex(*_hsl_to_rgb((h+210)%360, s, l))]

def gradient(c1, c2, steps=5):
    r1, g1, b1 = int(c1[1:3],16), int(c1[3:5],16), int(c1[5:7],16)
    r2, g2, b2 = int(c2[1:3],16), int(c2[3:5],16), int(c2[5:7],16)
    return [_rgb_to_hex(round(r1+(r2-r1)*i/(steps-1)), round(g1+(g2-g1)*i/(steps-1)),
            round(b1+(b2-b1)*i/(steps-1))) for i in range(steps)]

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description="Palette generator")
    p.add_argument("hue", type=float, help="Base hue (0-360)")
    p.add_argument("-t", "--type", default="triadic", choices=["complementary","triadic","analogous","monochromatic","split"])
    args = p.parse_args()
    fn = {"complementary": complementary, "triadic": triadic, "analogous": analogous,
          "monochromatic": monochromatic, "split": split_complementary}[args.type]
    for c in fn(args.hue):
        print(c)
