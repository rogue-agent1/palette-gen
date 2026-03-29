#!/usr/bin/env python3
"""palette_gen - Color palette generator with harmony rules."""
import math, sys, random

def hsl_to_rgb(h, s, l):
    s, l = s/100, l/100
    if s == 0:
        v = int(l*255)
        return (v, v, v)
    def hue2rgb(p, q, t):
        if t < 0: t += 1
        if t > 1: t -= 1
        if t < 1/6: return p + (q-p)*6*t
        if t < 1/2: return q
        if t < 2/3: return p + (q-p)*(2/3-t)*6
        return p
    q = l*(1+s) if l < 0.5 else l+s-l*s
    p = 2*l - q
    h /= 360
    return (int(hue2rgb(p,q,h+1/3)*255), int(hue2rgb(p,q,h)*255), int(hue2rgb(p,q,h-1/3)*255))

def rgb_to_hex(r, g, b):
    return f"#{r:02x}{g:02x}{b:02x}"

def complementary(h, s=70, l=50):
    return [hsl_to_rgb(h, s, l), hsl_to_rgb((h+180)%360, s, l)]

def analogous(h, s=70, l=50, spread=30):
    return [hsl_to_rgb((h+i*spread)%360, s, l) for i in range(-1, 2)]

def triadic(h, s=70, l=50):
    return [hsl_to_rgb((h+i*120)%360, s, l) for i in range(3)]

def split_complementary(h, s=70, l=50):
    return [hsl_to_rgb(h, s, l), hsl_to_rgb((h+150)%360, s, l), hsl_to_rgb((h+210)%360, s, l)]

def tetradic(h, s=70, l=50):
    return [hsl_to_rgb((h+i*90)%360, s, l) for i in range(4)]

def monochromatic(h, s=70, count=5):
    return [hsl_to_rgb(h, s, 20 + i * (60 / (count-1))) for i in range(count)]

def random_palette(n=5, seed=None):
    if seed is not None:
        random.seed(seed)
    h = random.randint(0, 359)
    return [hsl_to_rgb((h + random.randint(0, 360)) % 360,
                       random.randint(40, 90),
                       random.randint(30, 70)) for _ in range(n)]

def gradient(c1, c2, steps=5):
    return [tuple(int(c1[i] + (c2[i]-c1[i]) * t / (steps-1)) for i in range(3))
            for t in range(steps)]

def display(colors, label=""):
    if label:
        print(f"\n{label}:")
    for c in colors:
        h = rgb_to_hex(*c)
        block = f"\033[48;2;{c[0]};{c[1]};{c[2]}m    \033[0m"
        print(f"  {block} {h} RGB({c[0]},{c[1]},{c[2]})")

def test():
    # Complementary
    c = complementary(0)
    assert len(c) == 2
    assert c[0] == hsl_to_rgb(0, 70, 50)
    
    # Analogous
    a = analogous(120)
    assert len(a) == 3
    
    # Triadic
    t = triadic(0)
    assert len(t) == 3
    
    # Split complementary
    sc = split_complementary(0)
    assert len(sc) == 3
    
    # Tetradic
    te = tetradic(0)
    assert len(te) == 4
    
    # Monochromatic
    m = monochromatic(200, count=5)
    assert len(m) == 5
    
    # Gradient
    g = gradient((255,0,0), (0,0,255), 5)
    assert len(g) == 5
    assert g[0] == (255, 0, 0)
    assert g[-1] == (0, 0, 255)
    
    # Random (deterministic)
    r1 = random_palette(5, seed=42)
    r2 = random_palette(5, seed=42)
    assert r1 == r2
    
    print("All tests passed!")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        test()
    elif len(sys.argv) > 1:
        h = int(sys.argv[1])
        display(complementary(h), "Complementary")
        display(analogous(h), "Analogous")
        display(triadic(h), "Triadic")
        display(monochromatic(h), "Monochromatic")
    else:
        print("Usage: palette_gen.py <base_hue> | test")
