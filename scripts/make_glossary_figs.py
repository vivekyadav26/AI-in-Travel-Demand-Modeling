"""Generate the glossary figures in the ivory_teal theme.

Run: python scripts/make_glossary_figs.py assets/glossary
The method figures use the same small example (households described by size and cars)
so the methods can be compared on one case.
"""
import math, random, sys, os
from xml.sax.saxutils import escape

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

BG = "#F8F7F2"; TEAL = "#204E4A"; LINK = "#1F6B63"; CHAR = "#263238"; SLATE = "#55626B"
SAGE = "#DCE8DF"; SBLUE = "#56758C"; BORDER = "#D8DDD5"; WHITE = "#FFFFFF"
GREEN = "#7A9A84"; GOLD = "#C9A15B"; GOLD_D = "#86662A"; GRAY = "#8A8F98"
SERIF = "'Source Serif 4', Georgia, 'Times New Roman', serif"
SANS = "Inter, 'Segoe UI', Helvetica, Arial, sans-serif"


def T(x, y, s, size=14, weight=400, fill=CHAR, anchor="start", family=SANS, italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{st}>{escape(s)}</text>')


def wrap(s, size, width):
    cw = size * 0.53
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if len(t) * cw > width and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


def P(x, y, s, size=13, width=300, fill=SLATE, weight=400, lh=None, anchor="start"):
    lh = lh or size * 1.4
    return [T(x, y + i * lh, line, size, weight, fill, anchor) for i, line in enumerate(wrap(s, size, width))]


def R(x, y, w, h, fill, stroke="none", sw=1, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def arrow(x1, y1, x2, y2, color=TEAL, sw=1.6, dash=None):
    ang = math.atan2(y2 - y1, x2 - x1)
    a1 = (x2 - 9 * math.cos(ang - 0.4), y2 - 9 * math.sin(ang - 0.4))
    a2 = (x2 - 9 * math.cos(ang + 0.4), y2 - 9 * math.sin(ang + 0.4))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" '
            f'stroke-width="{sw}"{d}/><polygon points="{x2:.1f},{y2:.1f} {a1[0]:.1f},{a1[1]:.1f} '
            f'{a2[0]:.1f},{a2[1]:.1f}" fill="{color}"/>')


def svg(w, h, title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-labelledby="t d">\n<title id="t">{escape(title)}</title>\n'
            f'<desc id="d">{escape(desc)}</desc>\n<rect width="{w}" height="{h}" fill="{BG}"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def save(name, s):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(s)


# ------------------------------------------------------------------ IPF
SEED = [[3, 4, 1], [1, 5, 4], [0, 2, 5]]          # rows: size 1, 2, 3+; cols: cars 0, 1, 2+
ROW_T = [300, 350, 350]
COL_T = [150, 450, 400]


def ipf_steps():
    m = [list(map(float, r)) for r in SEED]
    out = [("Seed sample", "25 households, counts", [r[:] for r in m])]
    for it in range(30):
        for i in range(3):
            f = ROW_T[i] / sum(m[i]); m[i] = [v * f for v in m[i]]
        if it == 0:
            out.append(("Step 1", "scale each row to its household-size target", [r[:] for r in m]))
        for j in range(3):
            s = sum(m[i][j] for i in range(3)); f = COL_T[j] / s
            for i in range(3):
                m[i][j] *= f
        if it == 0:
            out.append(("Step 2", "scale each column to its car target", [r[:] for r in m]))
    out.append(("After 30 rounds", "rows and columns both match", m))
    return out


def fig_ipf():
    W, H = 1200, 440
    b = [T(40, 44, "Iterative proportional fitting on a seed of 25 households", 20, 600, TEAL, family=SERIF)]
    b += P(40, 70, "Rows are household size (1, 2, 3+ people). Columns are cars (0, 1, 2+). "
                   "Targets: 300 / 350 / 350 households by size and 150 / 450 / 400 by cars. "
                   "Sums in teal match their target; sums in gold do not yet.", 13.5, 1100)
    cell_w, cell_h, hdr = 56, 40, 30
    for k, (name, sub, m) in enumerate(ipf_steps()):
        x0 = 40 + k * 290
        y0 = 160
        b.append(T(x0, 128, name, 15, 600, CHAR))
        b += P(x0, 146, sub, 12, 250, SLATE)
        y0 = 178
        for j, lab in enumerate(["0 cars", "1", "2+"]):
            b.append(T(x0 + hdr + j * cell_w + cell_w / 2, y0 + 14, lab, 11.5, 500, SLATE, "middle"))
        b.append(T(x0 + hdr + 3 * cell_w + 30, y0 + 14, "sum", 11.5, 500, SLATE, "middle"))
        y0 += 22
        for i, lab in enumerate(["1", "2", "3+"]):
            b.append(T(x0 + hdr - 8, y0 + i * cell_h + 25, lab, 11.5, 500, SLATE, "end"))
            for j in range(3):
                cx, cy = x0 + hdr + j * cell_w, y0 + i * cell_h
                zero = SEED[i][j] == 0
                b.append(R(cx, cy, cell_w - 3, cell_h - 3, SAGE if zero else WHITE,
                           TEAL if zero else BORDER, 1.4 if zero else 1, 2, "4 3" if zero else None))
                b.append(T(cx + (cell_w - 3) / 2, cy + 24, f"{m[i][j]:.0f}", 14, 500, CHAR, "middle"))
            s = sum(m[i]); ok = k > 0 and abs(s - ROW_T[i]) < 0.5
            b.append(T(x0 + hdr + 3 * cell_w + 30, y0 + i * cell_h + 25, f"{s:.0f}", 13.5,
                       700 if ok else 500, TEAL if ok else GOLD_D, "middle"))
        yb = y0 + 3 * cell_h + 20
        b.append(T(x0 + hdr - 8, yb, "sum", 11.5, 500, SLATE, "end"))
        for j in range(3):
            s = sum(m[i][j] for i in range(3)); ok = k > 0 and abs(s - COL_T[j]) < 0.5
            b.append(T(x0 + hdr + j * cell_w + (cell_w - 3) / 2, yb, f"{s:.0f}", 13.5,
                       700 if ok else 500, TEAL if ok else GOLD_D, "middle"))
        if k < 3:
            b.append(arrow(x0 + 262, 260, x0 + 284, 260, GRAY, 1.4))
    # note on the zero cell
    zy = 200 + 2 * 40 + 38
    b += P(40, zy + 66, "The dashed cell (3+ people, no car) starts at 0 and stays 0. IPF only multiplies, "
                         "and zero times any factor is zero. A combination missing from the seed never appears.",
           13.5, 1100, TEAL, 600)
    return svg(W, H, "Iterative proportional fitting, step by step",
               "Four 3 by 3 tables of household size by cars: the seed counts, after scaling rows, after "
               "scaling columns, and after 30 rounds when both sets of targets match. The empty cell stays empty.", b)


# --------------------------------------------------------------- Entropy
def H_bits(p):
    return -sum(v * math.log2(v) for v in p if v > 0)


def kish(w):
    return sum(w) ** 2 / sum(v * v for v in w)


def kl(w, base):
    p = [v / sum(w) for v in w]; q = [v / sum(base) for v in base]
    return sum(a * math.log(a / c) for a, c in zip(p, q) if a > 0)


def fig_entropy():
    W, H = 1200, 700
    b = [T(40, 44, "Entropy measures how evenly something is spread", 20, 600, TEAL, family=SERIF)]
    b += P(40, 70, "100 trips shared among four modes. Even shares have the most entropy. "
                   "Everything on one mode has none.", 13.5, 1100)
    dists = [("Even", [.25, .25, .25, .25]), ("Uneven", [.40, .30, .20, .10]),
             ("Lopsided", [.85, .05, .05, .05]), ("All one mode", [1.0, 0, 0, 0])]
    modes = ["car", "bus", "bike", "walk"]
    for k, (name, p) in enumerate(dists):
        x0, base = 40 + k * 285, 250
        b.append(T(x0, 112, name, 15, 600, CHAR))
        for i, v in enumerate(p):
            bx = x0 + i * 52
            h = v * 110
            b.append(R(bx, base - h, 40, h, TEAL))
            b.append(T(bx + 20, base - h - 6, f"{v*100:.0f}", 11.5, 500, SLATE, "middle"))
            b.append(T(bx + 20, base + 16, modes[i], 11.5, 400, SLATE, "middle"))
        b.append(T(x0, base + 44, f"entropy {abs(H_bits(p)):.2f} bits", 14, 700, TEAL))
    b.append(f'<line x1="40" y1="330" x2="1160" y2="330" stroke="{BORDER}" stroke-width="1"/>')

    b.append(T(40, 372, "Entropy balancing: meet the control, move the weights as little as possible", 20, 600,
               TEAL, family=SERIF))
    b += P(40, 398, "Ten seed households, each starting at weight 100. The first three have no car. "
                    "Control: 450 zero-car households out of 1,000. Answers A and B both meet it.", 13.5, 1100)
    start = [100.0] * 10
    a = [150.0] * 3 + [550 / 7] * 7
    bb = [250.0, 100.0, 100.0] + [550 / 7] * 7
    panels = [("Start", start, "300 zero-car, short of 450"),
              ("Answer A: spread evenly", a, "what entropy balancing picks"),
              ("Answer B: piled on one household", bb, "same totals, worse weights")]
    for k, (name, w, note) in enumerate(panels):
        x0, base = 40 + k * 385, 600
        b.append(T(x0, 442, name, 15, 600, CHAR))
        b.append(T(x0, 460, note, 12.5, 400, SLATE, italic=True))
        for i, v in enumerate(w):
            bx = x0 + i * 32
            h = v * 0.48
            zero = i < 3
            b.append(R(bx, base - h, 24, h, TEAL if zero else SAGE, "none" if zero else GREEN, 1))
            b.append(T(bx + 12, base - h - 5, f"{v:.0f}", 10.5, 500, SLATE, "middle"))
        b.append(T(x0, base + 24, f"effective sample {kish(w):.1f} of 10", 13.5, 700, TEAL))
        b.append(T(x0, base + 44, f"distance from start {kl(w, start):.3f}", 13, 500, SLATE))
    b.append(R(40, 672, 14, 14, TEAL)); b.append(T(60, 684, "no car", 12, 400, SLATE))
    b.append(R(130, 672, 14, 14, SAGE, GREEN)); b.append(T(150, 684, "has a car", 12, 400, SLATE))
    return svg(W, H, "Entropy and entropy balancing",
               "Top: four mode-share distributions with entropy from 2 bits down to 0. Bottom: ten household "
               "weights before balancing and two answers that meet the same control; the even one keeps a "
               "larger effective sample and stays closer to the starting weights.", b)


# ------------------------------------------------------- Bayesian network
def fig_bn():
    W, H = 1200, 560
    b = [T(40, 44, "A Bayesian network builds a household one attribute at a time", 20, 600, TEAL, family=SERIF)]
    nodes = {"age": (60, 110, "Head's age"), "size": (60, 250, "Household size"),
             "workers": (290, 250, "Workers"), "income": (290, 390, "Income"), "cars": (60, 390, "Cars")}
    nw, nh = 170, 48
    for key, (x, y, lab) in nodes.items():
        b.append(R(x, y, nw, nh, WHITE, TEAL, 1.6, 6))
        b.append(T(x + nw / 2, y + 30, lab, 15, 600, TEAL, "middle"))
    b.append(arrow(145, 158, 145, 248))
    b.append(arrow(230, 274, 288, 274))
    b.append(arrow(375, 298, 375, 388))
    b.append(arrow(145, 298, 145, 388))
    b.append(arrow(290, 414, 232, 414))
    b += P(60, 480, "An arrow means \"depends on\". Cars depends on household size and income only, so the "
                    "model needs a small table of cars by size and income, not one cell for every combination "
                    "of all five attributes.", 13, 420)

    x0 = 560
    b.append(T(x0, 100, "Drawing one new household, top to bottom", 15, 600, CHAR))
    rows = [("1. Head's age", "no parents", [("<35", .22), ("35-49", .30), ("50-64", .27), ("65+", .21)], 1),
            ("2. Household size", "given age 35-49", [("1", .18), ("2", .26), ("3", .19), ("4+", .37)], 3),
            ("3. Workers", "given size 4+", [("0", .06), ("1", .38), ("2+", .56)], 1),
            ("4. Income", "given 1 worker", [("<$50k", .34), ("$50-100k", .41), ("$100k+", .25)], 1),
            ("5. Cars", "given size 4+ and $50-100k", [("0", .05), ("1", .38), ("2+", .57)], 1)]
    bw = 400
    for r, (lab, given, segs, pick) in enumerate(rows):
        y = 124 + r * 64
        b.append(T(x0, y + 16, lab, 13.5, 600, CHAR))
        b.append(T(x0, y + 34, given, 12, 400, SLATE, italic=True))
        sx = x0 + 190
        for i, (v, p) in enumerate(segs):
            w = p * bw
            on = i == pick
            b.append(R(sx, y, w - 2, 42, TEAL if on else SAGE))
            col = WHITE if on else CHAR
            b.append(T(sx + w / 2 - 1, y + 18, v, 11.5, 600, col, "middle"))
            b.append(T(sx + w / 2 - 1, y + 34, f"{p:.2f}".lstrip("0"), 11, 400, col, "middle"))
            sx += w
    yr = 124 + 5 * 64 + 16
    b.append(T(x0, yr + 4, "Result:", 13.5, 600, CHAR))
    b.append(T(x0 + 62, yr + 4, "head 35-49, 4+ people, 1 worker, $50-100k, 1 car", 14, 700, TEAL))
    b += P(x0, yr + 30, "Teal is the value drawn at each step. The probabilities are made up for the picture; "
                        "a real network learns them from the seed.", 12, 590, SLATE)
    return svg(W, H, "Bayesian network for a household",
               "Left: five attributes linked by arrows (age to size, size to workers and cars, workers to income, "
               "income to cars). Right: one household drawn attribute by attribute from conditional probabilities.", b)


# -------------------------------------------------------------------- VAE
def chips(x, y, vals, color):
    out = [R(x, y, 6, 26, color)]
    cx = x + 12
    for v in vals:
        w = len(v) * 7.0 + 16
        out.append(R(cx, y, w, 26, WHITE, BORDER, 1, 4))
        out.append(T(cx + w / 2, y + 17.5, v, 12, 500, CHAR, "middle"))
        cx += w + 5
    return out


def fig_vae():
    rnd = random.Random(11)
    W, H = 1200, 540
    b = [T(40, 44, "A variational autoencoder squeezes households onto a map and reads new ones off it", 20, 600,
           TEAL, family=SERIF)]
    groups = [("singles", TEAL, (560, 170)), ("couples", SBLUE, (700, 300)), ("families", GREEN, (560, 390))]
    seed = [(["1 person", "0 cars", "1 worker"], 0), (["1 person", "1 car", "0 workers"], 0),
            (["2 people", "1 car", "2 workers"], 1), (["2 people", "2 cars", "1 worker"], 1),
            (["4 people", "2 cars", "2 workers"], 2), (["5 people", "1 car", "1 worker"], 2)]
    b.append(T(40, 98, "Seed households", 15, 600, CHAR))
    for i, (vals, g) in enumerate(seed):
        b += chips(40, 116 + i * 40, vals, groups[g][1])
    # encoder
    b.append(f'<polygon points="320,140 400,190 400,330 320,380" fill="{SAGE}" stroke="{TEAL}" stroke-width="1.4"/>')
    b.append(T(360, 266, "encoder", 13, 600, TEAL, "middle"))
    b.append(arrow(400, 260, 440, 260))
    # latent map
    mx, my, mw, mh = 450, 100, 380, 340
    b.append(R(mx, my, mw, mh, WHITE, BORDER, 1, 4))
    b.append(T(mx + 10, my + 20, "the map (latent space)", 12, 500, SLATE))
    for name, col, (cx, cy) in groups:
        for _ in range(38):
            px = min(max(rnd.gauss(cx, 26), mx + 12), mx + mw - 12)
            py = min(max(rnd.gauss(cy, 20), my + 30), my + mh - 12)
            b.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.4" fill="{col}" fill-opacity="0.75"/>')
        lx, ly, an = {"singles": (cx + 52, cy - 34, "start"), "couples": (cx - 50, cy - 34, "end"),
                      "families": (cx - 64, cy - 44, "start")}[name]
        b.append(T(lx, ly, name, 13, 600, col, an))
    nx, ny = 650, 352
    b.append(f'<circle cx="{nx}" cy="{ny}" r="8" fill="none" stroke="{GOLD_D}" stroke-width="2.4"/>')
    b.append(f'<circle cx="{nx}" cy="{ny}" r="3" fill="{GOLD_D}"/>')
    b.append(T(nx + 14, ny + 26, "new point, between", 12.5, 600, GOLD_D))
    b.append(T(nx + 14, ny + 42, "couples and families", 12.5, 600, GOLD_D))
    # decoder
    b.append(arrow(830, 260, 868, 260))
    b.append(f'<polygon points="870,190 950,140 950,380 870,330" fill="{SAGE}" stroke="{TEAL}" stroke-width="1.4"/>')
    b.append(T(910, 266, "decoder", 13, 600, TEAL, "middle"))
    b.append(T(970, 226, "Decoded household", 15, 600, CHAR))
    b.append(R(970, 244, 6, 26, GOLD_D))
    yy = 244
    for v in ["3 people", "2 cars", "2 workers"]:
        w = len(v) * 7.0 + 16
        b.append(R(982, yy, w, 26, WHITE, GOLD_D, 1.4, 4))
        b.append(T(982 + w / 2, yy + 17.5, v, 12, 600, CHAR, "middle"))
        yy += 32
    b += P(970, 362, "Not in the seed. Could be new and real, or impossible, so it gets checked.", 12.5, 190, SLATE)
    b += P(40, 480, "Training teaches the encoder to place similar households near each other, and the decoder to "
                    "turn any point back into a household. Picking points the seed never occupied is how a VAE "
                    "proposes households the seed is missing.", 13.5, 1100)
    return svg(W, H, "Variational autoencoder",
               "Seed households pass through an encoder onto a two-dimensional map where singles, couples and "
               "families form clusters. A new point between clusters passes through the decoder and becomes a "
               "household that was not in the seed.", b)


# -------------------------------------------------------------------- GAN
def fig_gan():
    W, H = 1200, 560
    b = [T(40, 44, "A generative adversarial network trains a forger against a detector", 20, 600, TEAL,
           family=SERIF)]
    b.append(T(40, 120, "random", 12.5, 500, SLATE)); b.append(T(40, 136, "numbers", 12.5, 500, SLATE))
    b.append(arrow(98, 126, 136, 126))
    b.append(R(140, 96, 190, 64, WHITE, TEAL, 1.6, 6))
    b.append(T(235, 124, "Generator", 15, 600, TEAL, "middle"))
    b.append(T(235, 144, "makes fake households", 12, 400, SLATE, "middle"))
    b.append(R(140, 290, 190, 64, SAGE, TEAL, 1.2, 6))
    b.append(T(235, 318, "Seed households", 15, 600, TEAL, "middle"))
    b.append(T(235, 338, "real records", 12, 400, SLATE, "middle"))
    b.append(R(400, 190, 170, 70, WHITE, TEAL, 1.6, 6))
    b.append(T(485, 220, "Discriminator", 15, 600, TEAL, "middle"))
    b.append(T(485, 240, "real or fake?", 12, 400, SLATE, "middle"))
    b.append(arrow(330, 140, 398, 205))
    b.append(T(372, 160, "fake", 12, 500, SLATE))
    b.append(arrow(330, 310, 398, 248))
    b.append(T(372, 300, "real", 12, 500, SLATE))
    b.append(f'<path d="M485 190 V70 H235 V92" fill="none" stroke="{GOLD_D}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    b.append(f'<polygon points="235,95 230,85 240,85" fill="{GOLD_D}"/>')
    b.append(T(250, 64, "its mistakes tell the generator what gave it away", 12.5, 600, GOLD_D))
    b += P(40, 410, "Each round, the discriminator gets better at spotting fakes and the generator gets better at "
                    "making them. Training stops when the fakes are hard to tell apart. The generator is then used "
                    "alone to make as many households as needed.", 13.5, 530)

    real = [.28, .34, .15, .13, .06, .04]
    panels = [("Early in training", [.10, .22, .12, .25, .08, .23], "generated sizes look nothing like the seed"),
              ("After training", [.27, .33, .17, .12, .07, .04], "close to the seed, including the tail"),
              ("Mode collapse", [.05, .55, .02, .38, 0, 0], "only the easy sizes; large households vanish")]
    b.append(T(640, 92, "Household size: seed vs generated", 15, 600, CHAR))
    for k, (name, gen, note) in enumerate(panels):
        x0, base = 640 + k * 185, 300
        b.append(T(x0, 130, name, 13.5, 600, CHAR))
        for i in range(6):
            bx = x0 + i * 26
            hr, hg = real[i] * 230, gen[i] * 230
            b.append(R(bx, base - hr, 18, hr, TEAL))
            if hg > 0:
                b.append(R(bx - 2, base - hg, 22, hg, "none", GOLD_D, 2))
            b.append(T(bx + 9, base + 16, str(i + 1) if i < 5 else "6+", 11, 400, SLATE, "middle"))
        b += P(x0, base + 42, note, 12, 160, SLATE)
    b.append(R(640, 396, 14, 14, TEAL)); b.append(T(660, 408, "seed", 12, 400, SLATE))
    b.append(R(712, 396, 14, 14, "none", GOLD_D, 2)); b.append(T(732, 408, "generated", 12, 400, SLATE))
    b += P(640, 440, "Bar heights are made up for the picture.", 12, 500, SLATE)
    return svg(W, H, "Generative adversarial network",
               "A generator turns random numbers into fake households, a discriminator compares them with seed "
               "households, and its feedback trains the generator. Three histograms of household size show "
               "early training, a good fit, and mode collapse where large households are never generated.", b)


# ------------------------------------------------ Margin of error, soft controls
MOE_ROWS = [  # block group, ACS estimate, 90% MOE, independent count, soft result
    ("Block group A", 120, 20, 116, 118),
    ("Block group B", 45, 40, 68, 63),
    ("Block group C", 210, 35, 204, 207),
    ("Block group D", 30, 38, 12, 15),
]


def fig_moe():
    W, H = 1200, 520
    b = [T(40, 44, "A control with a margin of error is a range, not a number", 20, 600, TEAL, family=SERIF)]
    b += P(40, 70, "One-person households in four block groups. The band is the ACS estimate plus or minus its 90% "
                   "margin of error. A hard control makes the balancer hit the estimate exactly. A soft control lets "
                   "it land anywhere sensible in the band, and pulls less the wider the band is.", 13.5, 1100)
    ax0, ax1, vmax = 260, 900, 260
    sx = lambda v: ax0 + (ax1 - ax0) * v / vmax
    b.append(T(990, 132, "CV", 12.5, 600, SLATE, "middle"))
    b.append(T(1080, 132, "importance", 12.5, 600, SLATE, "middle"))
    for r, (name, est, moe, true, soft) in enumerate(MOE_ROWS):
        y = 170 + r * 62
        b.append(T(40, y + 5, name, 14, 600, CHAR))
        b.append(T(40, y + 23, f"estimate {est} ± {moe}", 12, 400, SLATE))
        b.append(R(sx(max(est - moe, 0)), y - 9, sx(est + moe) - sx(max(est - moe, 0)), 18, SAGE, GREEN, 1, 3))
        b.append(f'<line x1="{sx(est):.1f}" y1="{y-14}" x2="{sx(est):.1f}" y2="{y+14}" stroke="{TEAL}" stroke-width="2"/>')
        b.append(f'<circle cx="{sx(est):.1f}" cy="{y}" r="6" fill="{GOLD}" stroke="{GOLD_D}" stroke-width="1.5"/>')
        b.append(f'<polygon points="{sx(soft):.1f},{y-8} {sx(soft)+8:.1f},{y} {sx(soft):.1f},{y+8} {sx(soft)-8:.1f},{y}" '
                 f'fill="{TEAL}"/>')
        b.append(f'<circle cx="{sx(true):.1f}" cy="{y}" r="7" fill="none" stroke="{CHAR}" stroke-width="2"/>')
        cv = moe / 1.645 / est
        b.append(T(990, y + 5, f"{cv*100:.0f}%", 14, 600, GOLD_D if cv > 0.4 else CHAR, "middle"))
        b.append(T(1080, y + 5, f"{1/(1+cv*cv):.2f}", 14, 600, CHAR, "middle"))
    ya = 170 + 4 * 62 - 22
    b.append(f'<line x1="{ax0}" y1="{ya}" x2="{ax1}" y2="{ya}" stroke="{BORDER}" stroke-width="1"/>')
    for v in range(0, vmax + 1, 50):
        b.append(T(sx(v), ya + 18, str(v), 11.5, 400, SLATE, "middle"))
    b.append(T((ax0 + ax1) / 2, ya + 36, "one-person households", 12, 500, SLATE, "middle"))
    ly = ya + 70
    b.append(f'<circle cx="46" cy="{ly-4}" r="6" fill="{GOLD}" stroke="{GOLD_D}" stroke-width="1.5"/>')
    b.append(T(60, ly, "hard control result (= estimate)", 12, 400, SLATE))
    b.append(f'<polygon points="306,{ly-12} 314,{ly-4} 306,{ly+4} 298,{ly-4}" fill="{TEAL}"/>')
    b.append(T(322, ly, "soft control result", 12, 400, SLATE))
    b.append(f'<circle cx="472" cy="{ly-4}" r="7" fill="none" stroke="{CHAR}" stroke-width="2"/>')
    b.append(T(486, ly, "independent count (for example the decennial census)", 12, 400, SLATE))
    b += P(40, ly + 30, "CV is the coefficient of variation, (MOE / 1.645) / estimate. Importance here is "
                        "1 / (1 + CV²). Block groups B and D have CVs above 40%, so they pull less, and the other controls "
                        "move the soft result toward the independent count. The numbers are made up for the picture.",
           12, 1100, SLATE)
    return svg(W, H, "Margin of error and soft controls",
               "Four block groups, each with an ACS estimate and its margin-of-error band. The hard control result "
               "sits on the estimate; the soft control result moves inside the band toward an independent count, "
               "more so where the coefficient of variation is high.", b)


# --------------------------------------------------------------------- SRMSE
TRUE_JOINT = [[100, 150, 50], [30, 180, 140], [20, 120, 210]]  # same row and column totals as the IPF targets


def srmse(obs, syn):
    o = [v for r in obs for v in r]; s = [v for r in syn for v in r]
    so, ss, n = sum(o), sum(s), len(o)
    return math.sqrt(sum((a / so - c / ss) ** 2 for a, c in zip(o, s)) / n) / (1 / n)


def fig_srmse():
    syn = ipf_steps()[-1][2]
    W, H = 1200, 470
    b = [T(40, 44, "SRMSE: one number for how far a synthetic table is from the real one", 20, 600, TEAL,
           family=SERIF)]
    b += P(40, 70, "The IPF result from the first figure, scored against a made-up real population with the same "
                   "totals. Both sets of controls (size and cars) match exactly, so the marginal SRMSE is 0. The "
                   "joint table, which nobody controlled, is off.", 13.5, 1100)
    diff = [[syn[i][j] - TRUE_JOINT[i][j] for j in range(3)] for i in range(3)]
    tables = [("Real population", "not known in practice", TRUE_JOINT, False),
              ("Synthetic (IPF)", "matches every control", syn, False),
              ("Synthetic minus real", "households", diff, True)]
    cell_w, cell_h, hdr = 62, 40, 30
    for k, (name, sub, m, signed) in enumerate(tables):
        x0, y0 = 40 + k * 300, 186
        b.append(T(x0, 132, name, 15, 600, CHAR))
        b.append(T(x0, 150, sub, 12, 400, SLATE, italic=True))
        for j, lab in enumerate(["0 cars", "1", "2+"]):
            b.append(T(x0 + hdr + j * cell_w + cell_w / 2, y0 - 8, lab, 11.5, 500, SLATE, "middle"))
        for i, lab in enumerate(["1", "2", "3+"]):
            b.append(T(x0 + hdr - 8, y0 + i * cell_h + 25, lab, 11.5, 500, SLATE, "end"))
            for j in range(3):
                v = m[i][j]
                cx, cy = x0 + hdr + j * cell_w, y0 + i * cell_h
                fill = WHITE
                if signed and abs(v) >= 0.5:
                    fill = SAGE if v > 0 else "#F1E6CF"
                b.append(R(cx, cy, cell_w - 3, cell_h - 3, fill, BORDER, 1, 2))
                txt = f"{v:+.0f}" if signed else f"{v:.0f}"
                b.append(T(cx + (cell_w - 3) / 2, cy + 24, txt, 14, 600 if signed else 500,
                           (TEAL if v > 0 else GOLD_D) if signed and abs(v) >= 0.5 else CHAR, "middle"))
    rows = [sum(r) for r in syn]; cols = [sum(syn[i][j] for i in range(3)) for j in range(3)]
    trow = [sum(r) for r in TRUE_JOINT]; tcol = [sum(TRUE_JOINT[i][j] for i in range(3)) for j in range(3)]
    m_s = (srmse([trow], [rows]) + srmse([tcol], [cols])) / 2
    j_s = srmse(TRUE_JOINT, syn)
    x0 = 940
    b.append(T(x0, 210, "SRMSE", 15, 600, CHAR))
    b.append(T(x0, 244, f"{m_s:.2f}", 26, 700, TEAL))
    b.append(T(x0 + 76, 244, "controls (size, cars)", 12.5, 500, SLATE))
    b.append(T(x0, 290, f"{j_s:.2f}", 26, 700, GOLD_D))
    b.append(T(x0 + 76, 290, "size × cars, uncontrolled", 12.5, 500, SLATE))
    b += P(40, 360, "SRMSE takes the cell shares of both tables, squares the gaps, averages them, takes the root, and "
                    "divides by the average cell share (1 / number of cells). 0 is a perfect match. Because it is "
                    "standardized, tables with different numbers of cells can be compared, but larger tables with "
                    "many small cells still tend to score worse.", 13.5, 1100)
    return svg(W, H, "Standardized root mean square error",
               "Three 3 by 3 tables of household size by cars: a real population, the IPF synthetic population, and "
               "their difference. The controlled margins match exactly so their SRMSE is 0, while the uncontrolled "
               "joint table has a positive SRMSE.", b)


# ---------------------------------------------------------------- Noise floor
def fig_noise():
    W, H = 1200, 500
    b = [T(40, 44, "The noise floor: how much an ABM's results move when only the random seed changes", 20, 600,
           TEAL, family=SERIF)]
    b += P(40, 70, "Each dot is one ABM run. Gray dots run the same baseline population with different random seeds; "
                   "their spread is the noise floor. Teal dots run a changed population. A change counts only if it "
                   "clearly leaves the band.", 13.5, 1100)
    cases = [("Daily tours per person", 2.9, 3.4, "{:.2f}", [3.12, 3.18, 3.15], [3.14, 3.18, 3.17],
              "inside the noise floor: not an effect of the population"),
             ("Transit share of tours (%)", 10.0, 15.0, "{:.1f}", [11.8, 12.1, 12.0], [13.0, 13.3, 12.9],
              "well outside the noise floor: the population change matters")]
    for k, (name, lo, hi, fmt, noise, alt, verdict) in enumerate(cases):
        x0, x1, y = 60, 760, 190 + k * 140
        sx = lambda v, lo=lo, hi=hi, x0=x0, x1=x1: x0 + (x1 - x0) * (v - lo) / (hi - lo)
        b.append(T(40, y - 40, name, 15, 600, CHAR))
        b.append(R(sx(min(noise)), y - 22, sx(max(noise)) - sx(min(noise)), 44, SAGE, "none", 0, 3))
        b.append(f'<line x1="{x0}" y1="{y+28}" x2="{x1}" y2="{y+28}" stroke="{BORDER}" stroke-width="1"/>')
        step = (hi - lo) / 5
        for t in range(6):
            v = lo + t * step
            b.append(T(sx(v), y + 46, fmt.format(v), 11.5, 400, SLATE, "middle"))
        for v in noise:
            b.append(f'<circle cx="{sx(v):.1f}" cy="{y-8}" r="7" fill="{GRAY}"/>')
        for v in alt:
            b.append(f'<circle cx="{sx(v):.1f}" cy="{y+10}" r="7" fill="{TEAL}"/>')
        mn, ma = sum(noise) / 3, sum(alt) / 3
        sd = math.sqrt(sum((v - mn) ** 2 for v in noise) / 2)
        b.append(T(820, y - 6, f"difference {ma - mn:+.2f}", 14, 600, CHAR))
        b.append(T(820, y + 14, f"= {abs(ma - mn) / sd:.1f} × the seed-to-seed SD", 14, 700,
                   GOLD_D if abs(ma - mn) / sd > 3 else SLATE))
        b += P(820, y + 36, verdict, 12, 340, SLATE)
    ly = 470
    b.append(f'<circle cx="46" cy="{ly-4}" r="7" fill="{GRAY}"/>')
    b.append(T(60, ly, "same population, different ABM seed", 12, 400, SLATE))
    b.append(f'<circle cx="326" cy="{ly-4}" r="7" fill="{TEAL}"/>')
    b.append(T(340, ly, "changed population", 12, 400, SLATE))
    b.append(R(500, ly - 12, 22, 14, SAGE, "none", 0, 3))
    b.append(T(530, ly, "noise floor (range of the gray runs)", 12, 400, SLATE))
    b.append(T(880, ly, "Numbers are made up for the picture.", 12, 400, SLATE))
    return svg(W, H, "Noise floor",
               "Two number lines of ABM outputs. In the first, runs on a changed population fall inside the spread "
               "of repeated runs on the baseline population. In the second, they fall clearly outside it.", b)


save("glossary-moe.svg", fig_moe())
save("glossary-srmse.svg", fig_srmse())
save("glossary-noise-floor.svg", fig_noise())
save("glossary-ipf.svg", fig_ipf())
save("glossary-entropy.svg", fig_entropy())
save("glossary-bayesian-network.svg", fig_bn())
save("glossary-vae.svg", fig_vae())
save("glossary-gan.svg", fig_gan())
for s in ipf_steps():
    print(s[0], [[round(v, 1) for v in r] for r in s[2]])
