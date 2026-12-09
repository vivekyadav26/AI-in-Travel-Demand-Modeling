"""Generate the population-synthesis figures in the ivory_teal theme."""
import random, sys, os
from xml.sax.saxutils import escape

OUT = sys.argv[1]

BG = "#F8F7F2"; TEAL = "#204E4A"; LINK = "#1F6B63"; CHAR = "#263238"; SLATE = "#55626B"
SAGE = "#DCE8DF"; TERRA = "#B66A46"; TERRA_D = "#9A5537"; SBLUE = "#56758C"
BORDER = "#D8DDD5"; WHITE = "#FFFFFF"; GREEN = "#7A9A84"; GOLD = "#C9A15B"; GRAY = "#8A8F98"
SERIF = "'Source Serif 4', Georgia, 'Times New Roman', serif"
SANS = "Inter, 'Segoe UI', Helvetica, Arial, sans-serif"


def T(x, y, s, size=14, weight=400, fill=CHAR, anchor="start", family=SANS, italic=False, extra=""):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{st}{extra}>{escape(s)}</text>')


def wrap(s, size, width):
    cw = size * 0.5
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if len(t) * cw > width and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    if cur: lines.append(cur)
    return lines


def svg(w, h, title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-labelledby="t d">\n<title id="t">{escape(title)}</title>\n'
            f'<desc id="d">{escape(desc)}</desc>\n<rect width="{w}" height="{h}" fill="{BG}"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def save(name, s):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(s)


# ---------------------------------------------------------------- Fig 1
def fig_missing():
    rnd = random.Random(7)
    W, H = 1280, 600
    b = []
    x0, n, gap_i = 250, 24, 15
    sw = 27.0
    cx = lambda i: x0 + i * sw + sw / 2
    gx = cx(gap_i)
    # top strip: households as stacks of person squares
    base = 150
    sizes = [rnd.choice([1, 1, 2, 2, 2, 3, 3, 4, 4, 5]) for _ in range(n)]
    sizes[gap_i] = 5
    bands = [("Auto ownership", "cars per household"), ("Day pattern", "time out of home"),
             ("Destinations", "where trips go"), ("Mode", "car, transit or walk"),
             ("Assignment", "trips on the network")]
    by0, bh, bgap = 190, 66, 10
    bottom = by0 + len(bands) * (bh + bgap) - bgap
    # gap channel through everything
    b.append(f'<rect x="{gx-12:.1f}" y="{base-5*11-8}" width="24" height="{bottom-(base-5*11-8)}" '
             f'fill="{SAGE}" stroke="{TEAL}" stroke-width="1.5" stroke-dasharray="5 4" rx="3"/>')
    b.append(T(40, 104, "Seed sample", 16, 600, TEAL))
    b.append(T(40, 124, "one stack = one household", 12.5, 400, SLATE))
    b.append(T(40, 141, "one square = one person", 12.5, 400, SLATE))
    for i in range(n):
        for k in range(sizes[i]):
            y = base - (k + 1) * 11
            if i == gap_i:
                b.append(f'<rect x="{cx(i)-4.5:.1f}" y="{y}" width="9" height="9" fill="none" '
                         f'stroke="{TEAL}" stroke-width="1.2" stroke-dasharray="2 2"/>')
            else:
                b.append(f'<rect x="{cx(i)-4.5:.1f}" y="{y}" width="9" height="9" fill="{TEAL}"/>')
    # callout for the gap
    b.append(f'<path d="M{gx:.1f} 82 V60 H{gx+30:.1f}" fill="none" stroke="{TEAL}" stroke-width="1.2"/>')
    b.append(T(gx + 36, 58, "Never sampled: three generations,", 13.5, 600, TEAL))
    b.append(T(gx + 36, 76, "five people, no car", 13.5, 600, TEAL))
    b.append(f'<line x1="40" y1="{base+14}" x2="1240" y2="{base+14}" stroke="{BORDER}" stroke-width="1.5"/>')
    notes = ["The auto ownership model never sees it.",
             "No day pattern is drawn for any of its five people.",
             "None of its trips get a destination.",
             "A fare or service change has no one here to shift.",
             "Its trips never load on the network. No step reports the gap."]
    modes = [SLATE, SBLUE, GREEN]
    for j, (name, sub) in enumerate(bands):
        y0 = by0 + j * (bh + bgap)
        b.append(f'<rect x="{x0-8}" y="{y0}" width="{n*sw+16:.0f}" height="{bh}" fill="{WHITE}" '
                 f'fill-opacity="0.55" stroke="{BORDER}" stroke-width="1"/>')
        b.append(T(40, y0 + 30, name, 15, 600, TEAL))
        b.append(T(40, y0 + 49, sub, 12.5, 400, SLATE))
        for i in range(n):
            if i == gap_i:
                continue
            c = cx(i)
            if j == 0:
                cars = rnd.choice([0, 1, 1, 2, 2, 3]) if sizes[i] > 1 else rnd.choice([0, 1, 1])
                for k in range(cars):
                    b.append(f'<rect x="{c-6:.1f}" y="{y0+bh-14-k*12}" width="12" height="8" rx="2" fill="{SBLUE}"/>')
                if cars == 0:
                    b.append(f'<line x1="{c-4:.1f}" y1="{y0+bh-10}" x2="{c+4:.1f}" y2="{y0+bh-10}" stroke="{GRAY}" stroke-width="1.5"/>')
            elif j == 1:
                top, h = y0 + 8, bh - 16
                b.append(f'<rect x="{c-3:.1f}" y="{top}" width="6" height="{h}" fill="{SAGE}"/>')
                t = rnd.uniform(0.15, 0.35)
                for _ in range(rnd.choice([1, 1, 2])):
                    d = rnd.uniform(0.1, 0.35)
                    if t + d > 0.95: break
                    b.append(f'<rect x="{c-3:.1f}" y="{top+t*h:.1f}" width="6" height="{d*h:.1f}" fill="{TEAL}"/>')
                    t += d + rnd.uniform(0.05, 0.2)
            elif j == 2:
                for _ in range(rnd.choice([1, 2, 2, 3])):
                    yy = y0 + rnd.uniform(12, bh - 12)
                    b.append(f'<circle cx="{c+rnd.uniform(-6,6):.1f}" cy="{yy:.1f}" r="3" fill="{LINK}"/>')
            elif j == 3:
                k = rnd.choice([1, 2, 2, 3])
                for q in range(k):
                    b.append(f'<circle cx="{c:.1f}" cy="{y0+16+q*16}" r="5" fill="{rnd.choice(modes + [SLATE, SLATE])}"/>')
            else:
                h = rnd.uniform(10, bh - 16)
                b.append(f'<line x1="{c:.1f}" y1="{y0+bh-8}" x2="{c:.1f}" y2="{y0+bh-8-h:.1f}" stroke="{SLATE}" stroke-width="3"/>')
        b.append(f'<path d="M{x0+n*sw+16:.0f} {y0+bh/2} H{x0+n*sw+36:.0f}" stroke="{TEAL}" stroke-width="1.2" stroke-dasharray="3 3"/>')
        for k, line in enumerate(wrap(notes[j], 13.5, 290)):
            b.append(T(x0 + n * sw + 44, y0 + 30 + k * 18, line, 13.5, 400, CHAR))
    # mode legend
    ly = bottom + 34
    lx = 250
    b.append(T(lx, ly, "Mode:", 12.5, 600, SLATE))
    for k, (col, lab) in enumerate([(SLATE, "car"), (SBLUE, "transit"), (GREEN, "walk")]):
        b.append(f'<circle cx="{lx+60+k*90}" cy="{ly-4}" r="5" fill="{col}"/>')
        b.append(T(lx + 70 + k * 90, ly, lab, 12.5, 400, SLATE))
    b.append(T(1240, ly, "Illustrative households, not model output.", 12.5, 400, SLATE, "end", italic=True))
    desc = ("Illustration of one household type missing from the seed sample: a three-generation, five-person "
            "household with no car. Because the synthesizer never produces it, it is also absent from every later "
            "step: auto ownership, day pattern, destinations, mode and assignment. Nothing reports the gap.")
    return svg(W, H, "A household the seed never sampled is missing from every later step", desc, b)


# ---------------------------------------------------------------- Fig 2
def fig_scatter():
    W, H = 1280, 700
    b = []
    L, R, Tp, B = 130, 900, 70, 590
    xr, yr = (30, 90), (60, 100)
    px = lambda r: L + (r - xr[0]) / (xr[1] - xr[0]) * (R - L)
    py = lambda p: Tp + (yr[1] - p) / (yr[1] - yr[0]) * (B - Tp)
    b.append(f'<rect x="{L}" y="{Tp}" width="{R-L}" height="{B-Tp}" fill="{WHITE}" fill-opacity="0.55" stroke="{BORDER}"/>')
    for v in range(30, 91, 10):
        b.append(f'<line x1="{px(v):.1f}" y1="{Tp}" x2="{px(v):.1f}" y2="{B}" stroke="{BORDER}"/>')
        b.append(T(px(v), B + 22, f"{v}%", 13, 400, SLATE, "middle"))
    for v in range(60, 101, 10):
        b.append(f'<line x1="{L}" y1="{py(v):.1f}" x2="{R}" y2="{py(v):.1f}" stroke="{BORDER}"/>')
        b.append(T(L - 10, py(v) + 4, f"{v}%", 13, 400, SLATE, "end"))
    b.append(T((L + R) / 2, B + 52, "Diversity: share of real attribute combinations the model generates (recall)", 14, 600, TEAL, "middle"))
    b.append(T(0, 0, "Feasibility: share of generated combinations that exist (precision)", 14, 600, TEAL, "middle",
               extra=f' transform="translate({L-62},{(Tp+B)/2}) rotate(-90)"'))
    # reweighting line at 100%
    b.append(f'<line x1="{L}" y1="{Tp}" x2="{R}" y2="{Tp}" stroke="{TEAL}" stroke-width="4"/>')
    b.append(T(L + 12, Tp + 22, "Reweighting (IPF, IPU, raking) sits on this line: it copies real seed records,", 13, 600, TEAL))
    b.append(T(L + 12, Tp + 40, "so nothing is impossible, but nothing the seed missed appears either.", 13, 400, TEAL))
    # Abbasi (squares, other generative)
    ab = [("Fuse first, then GAN", 33.5, 65.8, "right"), ("Joint GAN", 40.4, 80.9, "left"),
          ("+ diversity penalty", 50.4, 81.3, "below")]
    pts = [(px(r), py(p)) for _, r, p, _ in ab]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        b.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{TEAL}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    for (lab, r, p, pos), (x, y) in zip(ab, pts):
        b.append(f'<rect x="{x-7:.1f}" y="{y-7:.1f}" width="14" height="14" fill="{TEAL}"/>')
        if pos == "right":
            b.append(T(x + 14, y + 5, lab, 13.5, 400, CHAR))
        elif pos == "left":
            b.append(T(x - 14, y + 5, lab, 13.5, 400, CHAR, "end"))
        else:
            b.append(T(x, y + 26, lab, 13.5, 400, CHAR, "middle"))
    # Lim (circles)
    lim = [("Fine-tuned small LLM, Bayesian-network order", 76.0, 95.3, TERRA, "but looser fit to the marginals"),
           ("Same LLM, random attribute order", 80.3, 90.8, TERRA, None),
           ("WGAN", 80.8, 81.4, TEAL, None),
           ("VAE", 81.5, 73.6, TEAL, None),
           ("GPT-4o, few-shot", 50.2, 84.6, TERRA, None)]
    for lab, r, p, col, sub in lim:
        x, y = px(r), py(p)
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{col}"/>')
        b.append(T(x - 14, y + 5, lab, 13.5, 400, CHAR, "end"))
        if sub:
            b.append(T(x - 14, y + 23, sub, 13, 400, TERRA_D, "end", italic=True))
    # right panel
    X = 940
    b.append(T(X, 92, "How to read it", 20, 600, TEAL, family=SERIF))
    rows = [("c", TERRA, "uses a language model"), ("c", TEAL, "other generative model")]
    y = 128
    for kind, col, lab in rows:
        b.append(f'<circle cx="{X+8}" cy="{y-5}" r="8" fill="{col}"/>')
        b.append(T(X + 26, y, lab, 14, 400, CHAR)); y += 30
    y += 10
    b.append(f'<circle cx="{X+8}" cy="{y-5}" r="7" fill="none" stroke="{SLATE}" stroke-width="2"/>')
    b.append(T(X + 26, y, "Lim et al. (2026)", 14, 600, CHAR))
    b.append(T(X + 26, y + 19, "Korean travel survey, 5% sample", 13, 400, SLATE)); y += 52
    b.append(f'<rect x="{X+1}" y="{y-12}" width="14" height="14" fill="none" stroke="{SLATE}" stroke-width="2"/>')
    b.append(T(X + 26, y, "Abbasi et al. (2026)", 14, 600, CHAR))
    b.append(T(X + 26, y + 19, "Montreal OD survey + census", 13, 400, SLATE)); y += 60
    for line in wrap("The two studies use different data and definitions. Compare points within a study, not across.", 13.5, 290):
        b.append(T(X, y, line, 13.5, 400, CHAR)); y += 20
    y += 14
    for line in wrap("Nothing reaches the upper right corner: high feasibility and high diversity together.", 13.5, 290):
        b.append(T(X, y, line, 13.5, 400, CHAR)); y += 20
    y += 14
    for line in wrap("Fit to the control totals is the third axis, not shown. The LLM with the best feasibility had a looser fit than the VAE and WGAN.", 13.5, 290):
        b.append(T(X, y, line, 13.5, 400, SLATE)); y += 20
    desc = ("Scatter plot of feasibility (precision) against diversity (recall) for synthesizers in two studies. "
            "Lim et al. 2026: fine-tuned small LLM with Bayesian-network order 95.3% precision, 76.0% recall; same LLM "
            "with random order 90.8%, 80.3%; WGAN 81.4%, 80.8%; VAE 73.6%, 81.5%; GPT-4o few-shot 84.6%, 50.2%. "
            "Abbasi et al. 2026: fuse-first GAN 65.8%, 33.5%; joint GAN 80.9%, 40.4%; joint GAN with diversity "
            "penalty 81.3%, 50.4%. Reweighting methods sit at 100% precision but cannot add combinations the seed "
            "missed. No method reaches the upper right.")
    return svg(W, H, "Feasibility against diversity in recent population synthesizers", desc, b)


# ---------------------------------------------------------------- Fig 3
def fig_pipeline():
    W, H = 1280, 470
    b = []
    seed = [("2", "34, 31", "2", "1"), ("1", "68", "0", "1"), ("4", "41, 39, 9, 6", "2", "2"),
            ("3", "25, 24, 1", "1", "0"), ("2", "55, 52", "1", "2")]
    gen = [("5", "72, 44, 41, 12, 8", "2", "0", False), ("1", "19", "1", "0", False),
           ("1", "14", "1", "0", True)]
    cols = [(0, "persons"), (66, "ages"), (226, "workers"), (296, "cars")]
    PW = 360
    panels = [40, 460, 880]
    heads = ["1  Seed sample", "2  Generator adds, rules remove", "3  Balancer weights to controls"]
    subs = ["census microdata, as today", "BN, VAE, WGAN or fine-tuned small LLM", "IPU or entropy balancing, same controls"]
    top = 130; rh = 32
    for p, (x0, hd, sb) in enumerate(zip(panels, heads, subs)):
        b.append(T(x0, 56, hd, 21, 600, TEAL, family=SERIF))
        b.append(T(x0, 80, sb, 13.5, 400, SLATE))
        cl = cols if p < 2 else [(0, "persons"), (66, "ages"), (226, "cars"), (276, "weight")]
        for dx, name in cl:
            b.append(T(x0 + 12 + dx, top - 12, name.upper(), 11, 700, SLATE))
        b.append(f'<line x1="{x0}" y1="{top-4}" x2="{x0+PW}" y2="{top-4}" stroke="{BORDER}" stroke-width="1.5"/>')
        rows = [(r, "seed", False) for r in seed]
        if p >= 1:
            rows += [(g[:4], "gen", g[4]) for g in gen]
        if p == 2:
            rows = [r for r in rows if not r[2]]
        weights = [212, 48, 130, 95, 160, 37, 64]
        y = top
        wi = 0
        for (vals, kind, struck) in rows:
            fill = WHITE
            b.append(f'<rect x="{x0}" y="{y}" width="{PW}" height="{rh-4}" rx="3" fill="{fill}" fill-opacity="{0.4 if struck else 0.8}" stroke="{BORDER}"/>')
            if kind == "gen":
                b.append(f'<rect x="{x0}" y="{y}" width="5" height="{rh-4}" fill="{GOLD}"/>')
            col = SLATE if struck else CHAR
            if p < 2:
                cells = vals
                cdx = [c[0] for c in cols]
            else:
                cells = (vals[0], vals[1], vals[3])
                cdx = [0, 66, 226]
            for dx, v in zip(cdx, cells):
                b.append(T(x0 + 12 + dx, y + 19, v, 14, 400, col))
            if struck:
                b.append(f'<line x1="{x0+8}" y1="{y+13}" x2="{x0+PW-8}" y2="{y+13}" stroke="{CHAR}" stroke-width="1.6"/>')
                b.append(T(x0 + 12, y + rh + 14, "rejected: no one under 16 lives alone", 13, 400, TERRA_D, italic=True))
                y += 22
            if p == 2:
                w = weights[wi]; wi += 1
                b.append(f'<rect x="{x0+276}" y="{y+8}" width="{w*0.25:.1f}" height="12" fill="{TEAL}"/>')
                b.append(T(x0 + 276 + w * 0.25 + 6, y + 19, str(w), 12.5, 400, SLATE))
            y += rh
        if p == 2:
            b.append(T(x0, y + 22, "Then integerize and place in zones, as now.", 13.5, 400, CHAR))
    # arrows between panels
    for k, (lab1, lab2) in enumerate([("BN, VAE, WGAN or", "fine-tuned small LLM"), ("IPU or entropy", "balancing")]):
        ax = panels[k] + PW + 8
        bx = panels[k + 1] - 8
        y = 216
        b.append(f'<path d="M{ax} {y} H{bx-2}" stroke="{TEAL}" stroke-width="2" marker-end="url(#ah2)"/>')

    b.insert(0, f'<defs><marker id="ah2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{TEAL}"/></marker></defs>')
    ly = 440
    b.append(f'<rect x="40" y="{ly-13}" width="5" height="16" fill="{GOLD}"/>')
    b.append(T(54, ly, "generated record", 13, 400, SLATE))
    b.append(T(1240, ly, "Illustrative records and weights.", 13, 400, SLATE, "end", italic=True))
    desc = ("Three panels of household records. Panel 1, the seed sample: five census microdata households. Panel 2: "
            "a generative model (Bayesian network, VAE, WGAN or a fine-tuned small LLM) adds three new households, "
            "including a five-person, three-generation household with no car; a feasibility rule rejects one, a "
            "14-year-old living alone. Panel 3: the existing balancer (IPU or entropy balancing) weights the enlarged "
            "pool to the same control totals, then integerization and zone placement run as before.")
    return svg(W, H, "Swap the seed, keep the balancer", desc, b)


# ---------------------------------------------------------------- Fig 4
def fig_when():
    W = 1280
    b = []
    stages = ["Control tables", "Seed sample", "Generator", "Balancer", "Integerize, place", "Forecast year", "Outputs"]
    x0, cw = 200, 148
    sy = 52
    for i, s in enumerate(stages):
        x = x0 + i * cw
        new = s == "Generator"
        b.append(f'<rect x="{x}" y="{sy}" width="{cw-14}" height="40" rx="4" fill="{SAGE if not new else WHITE}" '
                 f'stroke="{TEAL}" stroke-width="{1.5 if new else 0}" {"stroke-dasharray=\"5 3\"" if new else ""}/>')
        b.append(T(x + (cw - 14) / 2, sy + 25, s, 14, 600, TEAL, "middle"))
        if i < len(stages) - 1:
            b.append(f'<path d="M{x+cw-12} {sy+20} H{x+cw-3}" stroke="{TEAL}" stroke-width="1.5" marker-end="url(#ah3)"/>')
    b.insert(0, f'<defs><marker id="ah3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{TEAL}"/></marker></defs>')
    b.append(T(x0 + 2 * cw + (cw - 14) / 2, sy + 60, "new step", 12, 400, SLATE, "middle", italic=True))
    bands = [("Now", "no new method"), ("Pilot", "one region, one run"),
             ("Later", "after more evidence"), ("Watch", "research only")]
    items = {
        0: [(0, "Treat noisy tables as soft targets (margins of error)", False),
            (3, "Count seed households used; report N_eff, multi-way fit, spread over runs", False),
            (4, "Quasirandom integer sampling", False),
            (6, "Swap test: do the ABM's outputs move?", False)],
        1: [(1, "Fuse survey and census in one model", False),
            (1, "Borrow structure from a donor region (copula)", False),
            (2, "Enrich thin seeds, then filter by rules", False),
            (2, "Whole households at once (one-step Gibbs)", False)],
        2: [(0, "Scenario targets, with a compatibility check", False),
            (2, "Small fine-tuned LLM as plausibility filter", True),
            (5, "Project, then resample when new data arrive", False)],
        3: [(1, "Sample-free LLM, only where no microdata", True),
            (2, "Generators steered by LLM personas", True),
            (6, "One model for people and travel diaries", False),
            (6, "Shareable populations with privacy guarantees", False)],
    }
    y0 = 130
    W_end = x0 + 7 * cw - 14
    for j, (name, sub) in enumerate(bands):
        # lay out chips, stacking within a cell
        fill = {}
        chips = []
        for col, text, llm in items[j]:
            lines = wrap(text, 13, cw - 32)
            h = 14 + 18 * len(lines)
            yy = y0 + 16 + fill.get(col, 0)
            fill[col] = fill.get(col, 0) + h + 10
            chips.append((col, lines, llm, yy, h))
        bh = max(96, max(fill.values()) + 22)
        if j % 2 == 0:
            b.append(f'<rect x="30" y="{y0}" width="{W_end-30}" height="{bh}" fill="{WHITE}" fill-opacity="0.55"/>')
        b.append(f'<line x1="30" y1="{y0}" x2="{W_end}" y2="{y0}" stroke="{BORDER}"/>')
        b.append(T(40, y0 + 34, name, 19, 600, TEAL, family=SERIF))
        b.append(T(40, y0 + 55, sub, 12.5, 400, SLATE))
        for col, lines, llm, yy, h in chips:
            x = x0 + col * cw
            b.append(f'<rect x="{x}" y="{yy}" width="{cw-14}" height="{h}" rx="3" fill="{WHITE}" stroke="{BORDER}"/>')
            b.append(f'<rect x="{x}" y="{yy}" width="5" height="{h}" fill="{TERRA if llm else TEAL}"/>')
            for k, line in enumerate(lines):
                b.append(T(x + 14, yy + 22 + k * 18, line, 13, 400, CHAR))
        y0 += bh
    endy = y0
    b.append(f'<line x1="30" y1="{endy}" x2="{W_end}" y2="{endy}" stroke="{BORDER}"/>')
    ly = endy + 32
    b.append(f'<rect x="40" y="{ly-13}" width="5" height="16" fill="{TERRA}"/>')
    b.append(T(54, ly, "uses a language model", 13, 400, SLATE))
    b.append(f'<rect x="250" y="{ly-13}" width="5" height="16" fill="{TEAL}"/>')
    b.append(T(264, ly, "other methods", 13, 400, SLATE))
    b.append(T(1240, ly, "Lower on the page: needs more evidence first.", 13, 400, SLATE, "end", italic=True))
    H = int(ly + 28)
    desc = ("Where each new method plugs into the population synthesis pipeline (control tables, seed sample, "
            "generator, balancer, integerize and place, forecast year, outputs) and how much evidence it needs first. "
            "Now: soft targets for noisy tables; count seed households used and report effective sample size, "
            "multi-way fit and spread over runs; quasirandom integer sampling; swap test on ABM outputs. Pilot: "
            "survey and census fusion, copula transfer from a donor region, seed enrichment with a rule filter, "
            "one-step Gibbs households. Later: scenario targets with a compatibility check, a small fine-tuned LLM as "
            "plausibility filter, project then resample for forecast years. Watch: sample-free LLM where no microdata "
            "exist, persona-conditioned generators, joint people-and-diary models, privacy-guaranteed shareable populations.")
    return svg(W, H, "Where the new methods plug in, and how much evidence each needs", desc, b)


save("popsyn-missing-household.svg", fig_missing())
save("popsyn-feasibility-diversity.svg", fig_scatter())
save("popsyn-swap-the-seed.svg", fig_pipeline())
save("popsyn-when-to-adopt.svg", fig_when())
print("ok")
