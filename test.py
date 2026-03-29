from palette_gen import complementary, triadic, analogous, gradient
c = complementary(0)
assert len(c) == 2
t = triadic(120)
assert len(t) == 3
a = analogous(60)
assert len(a) == 5
g = gradient("#000000", "#ffffff", 5)
assert len(g) == 5
assert g[0] == "#000000"
assert g[-1] == "#ffffff"
print("Palette tests passed")