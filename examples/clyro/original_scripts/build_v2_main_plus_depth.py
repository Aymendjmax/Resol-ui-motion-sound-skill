import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf

sr = 48000
DUR = 17.482
TAIL = 3.0
NT = int((DUR + TAIL) * sr)
rng = np.random.default_rng(2026)

dry = np.zeros((NT, 2))
rvb = np.zeros(NT)   # long plate send
rsm = np.zeros(NT)   # short room send

def db(x): return 10 ** (x / 20)

def pan_gains(p):
    a = (np.clip(p, -1, 1) + 1) * np.pi / 4
    return np.cos(a), np.sin(a)

def norm(x):
    m = np.max(np.abs(x))
    return x / m if m > 0 else x

def lp(x, fc, order=2):
    return sg.sosfilt(sg.butter(order, fc, 'low', fs=sr, output='sos'), x, axis=0)

def hp(x, fc, order=2):
    return sg.sosfilt(sg.butter(order, fc, 'high', fs=sr, output='sos'), x, axis=0)

def bp(x, lo, hi, order=2):
    return sg.sosfilt(sg.butter(order, [lo, hi], 'band', fs=sr, output='sos'), x, axis=0)

def place(sig, t0, gain_db, pan=0.0, rv=0.0, rs=0.0):
    i0 = int(round(t0 * sr))
    if i0 >= NT: return
    n = min(len(sig), NT - i0)
    s = sig[:n] * db(gain_db)
    if s.ndim == 1:
        if np.ndim(pan) == 0:
            gl, gr = pan_gains(pan)
        else:
            gl, gr = pan_gains(np.asarray(pan)[:n])
        L, R, mono = s * gl, s * gr, s
    else:
        gl, gr = pan_gains(pan if np.ndim(pan) == 0 else 0.0)
        L, R, mono = s[:, 0] * (gl * 1.414), s[:, 1] * (gr * 1.414), s.mean(axis=1)
    dry[i0:i0 + n, 0] += L
    dry[i0:i0 + n, 1] += R
    if rv: rvb[i0:i0 + n] += mono * rv
    if rs: rsm[i0:i0 + n] += mono * rs

# ------------------------------------------------------------------ voices
def detent(f, vel=1.0, dur=0.5, wood=0.6, bright=1.0):
    """Soft precision-gear detent: woody knock + tuned ring + tiny air transient."""
    n = int(dur * sr); t = np.arange(n) / sr
    att = np.sin(0.5 * np.pi * np.clip(t / 0.0018, 0, 1)) ** 2
    fb = f * 0.5 * (1 + 0.6 * np.exp(-t / 0.012))
    body = np.sin(2 * np.pi * np.cumsum(fb) / sr) * np.exp(-t / 0.035) * wood
    ring = np.zeros(n)
    for r, a, tau in [(1.0, 1.0, 0.16), (2.0, 0.20, 0.08), (3.01, 0.06, 0.04)]:
        ring += a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / tau)
    nz = bp(rng.standard_normal(n), 2200, 7000) * np.exp(-t / 0.0045) * 0.22 * bright
    sig = (body * 0.8 + ring * 0.7 + nz) * att
    sig = lp(sig, 8500 * bright + 1500)
    return norm(sig) * vel

def bell(f, dur=1.6, bright=1.0, detune=0.0025):
    """Soft glass bell, returns stereo with micro-detune for width."""
    n = int(dur * sr); t = np.arange(n) / sr
    att = np.sin(0.5 * np.pi * np.clip(t / 0.005, 0, 1)) ** 2
    out = []
    for d in (1 - detune, 1 + detune):
        s = np.zeros(n)
        for r, a, tau in [(1.0, 1.0, 0.40), (2.0, 0.26, 0.22), (3.0, 0.09, 0.12), (4.2, 0.03 * bright, 0.06)]:
            s += a * np.sin(2 * np.pi * f * d * r * t + rng.uniform(0, 6.28)) * np.exp(-t / (dur * tau))
        out.append(s * att)
    st = np.stack(out, axis=1)
    return norm(st)

def plink(f, dur=0.7):
    n = int(dur * sr); t = np.arange(n) / sr
    att = np.sin(0.5 * np.pi * np.clip(t / 0.0015, 0, 1)) ** 2
    s = np.zeros(n)
    for r, a, tau in [(1.0, 1.0, 0.30), (2.0, 0.22, 0.09), (4.0, 0.10, 0.03)]:
        s += a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / tau)
    s += bp(rng.standard_normal(n), 2500, 6500) * np.exp(-t / 0.003) * 0.15
    return norm(lp(s * att, 9500))

def pop(f, dur=0.25):
    n = int(dur * sr); t = np.arange(n) / sr
    att = np.sin(0.5 * np.pi * np.clip(t / 0.003, 0, 1)) ** 2
    fr = f * (0.62 + 0.38 * (1 - np.exp(-t / 0.018)))
    s = np.sin(2 * np.pi * np.cumsum(fr) / sr) * np.exp(-t / 0.05)
    s += 0.25 * np.sin(2 * np.pi * np.cumsum(fr * 2) / sr) * np.exp(-t / 0.025)
    return norm(lp(s * att, 7000))

def thump(f0=120, f1=52, dur=0.35):
    n = int(dur * sr); t = np.arange(n) / sr
    att = np.sin(0.5 * np.pi * np.clip(t / 0.004, 0, 1)) ** 2
    fr = f1 + (f0 - f1) * np.exp(-t / 0.05)
    s = np.sin(2 * np.pi * np.cumsum(fr) / sr) * np.exp(-t / 0.075) * att
    return norm(lp(s, 260))

def keytick(f, vel=1.0):
    n = int(0.09 * sr); t = np.arange(n) / sr
    att = np.sin(0.5 * np.pi * np.clip(t / 0.001, 0, 1)) ** 2
    s = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.014)
    s += 0.5 * np.sin(2 * np.pi * f * 0.5 * t) * np.exp(-t / 0.02)
    s += bp(rng.standard_normal(n), 2000, 6000) * np.exp(-t / 0.0025) * 0.35
    return norm(lp(s * att, 7500)) * vel

def paper(dur=0.22):
    n = int(dur * sr); t = np.arange(n) / sr
    s = np.zeros(n)
    for off, a in [(0.0, 1.0), (0.028, 0.7), (0.07, 0.5), (0.12, 0.3)]:
        i = int(off * sr)
        m = n - i
        tt = np.arange(m) / sr
        burst = bp(rng.standard_normal(m), 2500, 7500) * np.exp(-tt / 0.018) * a
        s[i:] += burst
    return norm(s) * np.sin(0.5 * np.pi * np.clip(t / 0.004, 0, 1)) ** 2

def svf_bp(x, fc, Q):
    g = np.tan(np.pi * np.clip(fc, 20, sr * 0.45) / sr)
    k = 1.0 / Q
    a1 = (1 / (1 + g * (g + k))).tolist()
    gl = g.tolist()
    ic1 = ic2 = 0.0
    y = [0.0] * len(x)
    xl = x.tolist()
    for i in range(len(xl)):
        gi = gl[i]; a = a1[i]
        a2 = gi * a
        v3 = xl[i] - ic2
        v1 = a * ic1 + a2 * v3
        v2 = ic2 + a2 * ic1 + gi * a2 * v3
        ic1 = 2 * v1 - ic1
        ic2 = 2 * v2 - ic2
        y[i] = v1
    return np.array(y)

def whoosh(dur, f0, f1, peak=0.55, q=0.8):
    n = int(dur * sr); t = np.linspace(0, 1, n)
    sm = t * t * (3 - 2 * t)
    fc = f0 * (f1 / f0) ** sm
    y = svf_bp(rng.standard_normal(n), fc, q)
    env = np.where(t < peak, np.sin(0.5 * np.pi * t / peak) ** 2,
                   np.cos(0.5 * np.pi * (t - peak) / (1 - peak)) ** 2)
    return norm(lp(y * env, 9000))

def gliss(f0, f1, dur, vib=5.0, vdepth=0.004, peak=0.8):
    n = int(dur * sr); t = np.arange(n) / sr; u = t / dur
    fr = f0 * (f1 / f0) ** (u * u * (3 - 2 * u)) * (1 + vdepth * np.sin(2 * np.pi * vib * t))
    ph = 2 * np.pi * np.cumsum(fr) / sr
    env = np.where(u < peak, np.sin(0.5 * np.pi * u / peak) ** 2, np.cos(0.5 * np.pi * (u - peak) / (1 - peak)) ** 2)
    return norm((np.sin(ph) + 0.25 * np.sin(2 * ph)) * env)

def rev(x):
    return x[::-1].copy()

def chord(freqs, dur, bright=1.0):
    return norm(sum(bell(f, dur, bright) for f in freqs))

# ------------------------------------------------------------------ pad bed
def build_pad():
    t = np.arange(NT) / sr
    chords = {
        'A': [146.83, 220.00, 329.63, 369.99],   # D add9
        'B': [123.47, 185.00, 293.66, 440.00],   # Bm7 (the "old way" section)
        'C': [196.00, 293.66, 440.00, 493.88],   # G add9 (apps)
    }
    def gate(points):
        tt = [p[0] for p in points]; vv = [p[1] for p in points]
        g = np.interp(t, tt, vv)
        return sg.sosfiltfilt(sg.butter(2, 1.2, 'low', fs=sr, output='sos'), g)
    gains = {
        'A': gate([(0, 1), (5.2, 1), (5.9, 0), (12.6, 0), (13.4, 1), (30, 1)]),
        'B': gate([(0, 0), (5.2, 0), (5.9, 1), (7.0, 1), (7.7, 0), (30, 0)]),
        'C': gate([(0, 0), (7.0, 0), (7.7, 1), (12.6, 1), (13.4, 0), (30, 0)]),
    }
    out = np.zeros(NT)
    for k, fs in chords.items():
        layer = np.zeros(NT)
        for j, f in enumerate(fs):
            for d, ph in ((-0.0014, 0.0), (0.0014, 1.7)):
                lfo = 0.75 + 0.25 * np.sin(2 * np.pi * (0.05 + 0.017 * j) * t + ph + j)
                layer += lfo * (np.sin(2 * np.pi * f * (1 + d) * t + ph) +
                                0.28 * np.sin(2 * np.pi * 2 * f * (1 + d) * t) +
                                0.08 * np.sin(2 * np.pi * 3 * f * (1 + d) * t))
        out += layer * gains[k]
    out = lp(out, 1500)
    # overall pad level curve (swells with the story)
    lvl = np.interp(t, [0, 1.2, 2.2, 2.52, 3.2, 4.8, 5.34, 5.8, 7.0, 7.45, 8.2, 12.6, 13.7, 14.86, 15.6, 17.0, 17.5, 30],
                       [0, .45, .5, .95, .55, .75, 1.0, .45, .45, .65, .55, .6, .75, 1.0, .7, .35, .15, 0])
    lvl = sg.sosfiltfilt(sg.butter(2, 1.5, 'low', fs=sr, output='sos'), lvl)
    return norm(out) * lvl

# ------------------------------------------------------------------ reverbs
def make_ir(rt, pre, seed, ratio=0.5):
    r = np.random.default_rng(seed)
    L = int(sr * (rt * 1.1 + pre)); t = np.arange(L) / sr; tt = np.clip(t - pre, 0, None)
    n = r.standard_normal(L)
    hi = lp(n, 9000) * np.exp(-6.9 * tt / (rt * ratio))
    lo = lp(n, 2200) * np.exp(-6.9 * tt / rt)
    ir = (hi * 0.6 + lo) * (t >= pre)
    ir *= np.minimum(tt / 0.008, 1)
    return ir / np.sqrt(np.sum(ir ** 2))

# ================================================================== SEQUENCE
D4, A4, B4, E5 = 293.66, 440.0, 493.88, 659.26
D5, F5s, A5, B5, D6 = 587.33, 739.99, 880.0, 987.77, 1174.66
E6, F6s, A6 = 1318.51, 1479.98, 1760.0

# --- opening: "the store that builds itself."
place(whoosh(0.5, 600, 2200, 0.6), 0.0, -34, 0)
place(bell(D4, 2.4), 0.10, -23, 0, rv=0.55)
place(detent(A4, 0.5), 0.17, -26, 0, rs=0.2)
place(detent(B4, 0.45), 0.72, -27, 0.05, rs=0.2)
place(pop(E5), 0.90, -20, 0, rs=0.25)
place(detent(E5, 0.7), 0.90, -22, 0, rv=0.2)
place(bell(E6, 1.0), 0.915, -36, 0.1, rv=0.5)
place(pop(A5), 1.45, -19, 0, rs=0.25)
place(bell(A5, 1.4), 1.455, -24, 0, rv=0.5)
place(bell(D6, 1.0), 1.49, -34, 0.15, rv=0.5)
place(detent(D5, 0.6), 1.77, -27, 0.1, rs=0.2)
place(whoosh(0.35, 2200, 4500, 0.5), 1.62, -36, np.linspace(-0.3, 0.3, int(0.35 * sr)))

# --- pill grows into the blue screen
place(whoosh(0.5, 400, 3800, 0.8), 2.08, -18, np.linspace(-0.15, 0.15, int(0.5 * sr)), rv=0.25)
place(rev(chord([D5, A5, F6s], 0.55)), 2.52 - 0.55, -28, 0, rv=0.3)
place(thump(), 2.52, -21, 0)
place(detent(D5, 0.8), 2.52, -20, 0, rs=0.2)
place(chord([A5, E6], 2.2), 2.53, -24, 0, rv=0.65)

def typed(times, pool, lock_f, lock_t, db0=-25, pan0=-0.15, pan1=0.15, rv=0.15):
    for i, tt in enumerate(times):
        f = float(rng.choice(pool))
        v = rng.uniform(0.35, 0.6)
        p = pan0 + (pan1 - pan0) * i / max(1, len(times) - 1)
        place(keytick(f, v), tt, db0 + rng.uniform(-1.5, 1), p, rs=0.15, rv=rv * 0.5)
    place(detent(lock_f, 0.85), lock_t, db0 + 4, 0, rs=0.2)
    place(bell(lock_f * 2 if lock_f < 900 else lock_f, 1.5), lock_t + 0.005, db0 - 1, 0, rv=0.55)

# "sells"
typed([2.60, 2.68, 2.76, 2.82, 2.88], [659, 740, 880], A5, 2.90)
# "automates" (list scrolls up while it is typed)
place(whoosh(0.32, 1500, 3500, 0.5), 3.34, -35, np.linspace(-0.2, 0.1, int(0.32 * sr)))
typed(list(np.linspace(3.44, 3.74, 9)), [740, 880, 988], B5, 3.78, db0=-25)
# "grows"
place(whoosh(0.30, 1700, 4000, 0.5), 4.34, -35, np.linspace(0.1, 0.25, int(0.30 * sr)))
typed(list(np.linspace(4.50, 4.72, 5)), [880, 988, 1175], D6, 4.76, db0=-25)

# --- the cloud mascot rises and swallows the screen
place(whoosh(0.56, 300, 5200, 0.88, 0.7), 4.80, -17, np.linspace(-0.3, 0.3, int(0.56 * sr)), rv=0.25)
place(gliss(D4, D6, 0.56, peak=0.9), 4.80, -30, 0, rv=0.4)
place(rev(chord([D5, A5, E6], 0.6)), 5.34 - 0.6, -27, 0, rv=0.3)
place(thump(), 5.32, -17, 0)
place(chord([D5, F5s, A5], 2.6), 5.33, -22, 0, rv=0.75)
place(whoosh(0.4, 4500, 600, 0.25), 5.40, -25, np.linspace(0.2, -0.2, int(0.4 * sr)), rv=0.3)
place(bell(D6, 1.2), 5.45, -32, 0.1, rv=0.5)

# --- "hire a developer" + invoice (the old way, quieter & more neutral)
typed(list(np.linspace(5.56, 5.72, 6)), [392, 440, 494], A4, 5.75, db0=-27, rv=0.1)
typed(list(np.linspace(5.82, 6.20, 9)), [392, 440, 494], D5 * 0.75, 6.23, db0=-27, rv=0.1)
place(paper(), 6.44, -28, 0.05, rs=0.3)
place(pop(370), 6.47, -22, 0, rs=0.25)
place(detent(A4, 0.5), 6.74, -30, 0.05, rs=0.2)

# --- "seven apps every month."
place(whoosh(0.4, 1200, 3200, 0.5), 7.00, -26, 0, rv=0.3)
tiles = [(7.16, F5s, 0.15), (7.21, A5, -0.20), (7.26, B5, -0.45), (7.30, D6, 0.40),
         (7.34, E6, 0.50), (7.38, F6s, -0.60), (7.43, A6, 0.35)]
for k, (tt, f, p) in enumerate(tiles):
    place(plink(f), tt, -26 + k * 0.4, p, rv=0.35, rs=0.1)
place(chord([D5, F5s, A5], 2.2), 7.45, -29, 0, rv=0.6)

# --- the app grid and the prompt pill
place(whoosh(0.35, 700, 3500, 0.5), 7.98, -26, 0, rv=0.3)
for k, (tt, p) in enumerate(zip([8.11, 8.15, 8.19, 8.23, 8.27], [-0.5, 0.0, 0.5, -0.3, 0.3])):
    place(keytick(float(rng.choice([494, 587, 659])), 0.7), tt, -29, p, rs=0.2)
place(pop(523), 8.17, -22, 0, rs=0.25)
place(bell(E5, 1.4), 8.18, -27, 0, rv=0.5)
place(whoosh(0.4, 1000, 2200, 0.5), 8.45, -34, 0, rv=0.2)

# --- cursor selects Shopify, drags it into the pill
place(whoosh(0.35, 1200, 2600, 0.6), 9.05, -34, np.linspace(0.8, 0.45, int(0.35 * sr)))
place(detent(A5, 0.9), 9.30, -21, 0.3, rs=0.2)
place(bell(E6, 1.0), 9.31, -31, 0.3, rv=0.45)
place(detent(A4, 0.8, wood=0.9), 9.62, -24, 0.45, rs=0.2)
place(gliss(520, 760, 0.55, peak=0.6), 9.66, -34, np.linspace(0.5, -0.3, int(0.55 * sr)), rv=0.2)
place(whoosh(0.55, 900, 2600, 0.6), 9.66, -31, np.linspace(0.5, -0.3, int(0.55 * sr)))
place(detent(D5, 1.0), 10.27, -19, -0.2, rs=0.25)
place(chord([F5s, A5], 1.6), 10.275, -24, -0.1, rv=0.55)
place(plink(E6), 10.30, -29, -0.2, rv=0.4)

# --- typing "bring my stuff from shopify"
txt = "bring my stuff from shopify"
for i, ch in enumerate(txt):
    tt = 11.25 + i * (0.70 / (len(txt) - 1)) + rng.uniform(-0.004, 0.004)
    f = 587.0 if ch == ' ' else float(rng.choice([784, 880, 988, 1175, 740]))
    v = 0.75 if ch == ' ' else rng.uniform(0.35, 0.55)
    place(keytick(f, v), tt, -26.5 + (1.5 if ch == ' ' else 0) + rng.uniform(-1.2, 1.0),
          -0.3 + 0.6 * i / (len(txt) - 1), rs=0.15, rv=0.06)
place(detent(D5, 0.5), 12.02, -29, 0, rs=0.2)

# --- send, transfer loader (ratchet spinning up), complete
place(whoosh(0.45, 800, 4200, 0.6), 12.42, -23, 0, rv=0.35)
place(bell(D5, 1.4), 12.62, -24, 0, rv=0.5)
place(bell(A5, 1.8), 12.70, -23, 0, rv=0.55)
place(detent(D5, 0.8), 12.66, -23, 0, rs=0.2)
place(pop(440), 12.86, -27, 0, rs=0.25)
prog_t = [12.90, 13.00, 13.10, 13.20, 13.30, 13.40, 13.50, 13.60, 13.70]
prog_p = [0, 1, 2, 5, 9, 15, 31, 69, 100]
scale = [D5, 659.26, F5s, A5, B5, D6, E6, F6s, A6]
steps = np.arange(0, 101, 2.5)
for k, pc in enumerate(steps[1:]):
    tt = float(np.interp(pc, prog_p, prog_t))
    idx = min(int(pc / 100 * (len(scale) - 1) + 0.5), len(scale) - 1)
    f = scale[idx]
    v = 0.35 + 0.45 * pc / 100
    place(detent(f, v, dur=0.3, bright=1.0), tt, -28 + 7 * pc / 100,
          -0.4 + 0.8 * pc / 100, rs=0.15, rv=0.1)
place(whoosh(0.7, 3500, 800, 0.3), 13.62, -29, np.linspace(0.0, -0.8, int(0.7 * sr)))
place(bell(A5, 1.8), 13.70, -24, -0.1, rv=0.6)
place(bell(D6, 2.4), 13.76, -24, 0.1, rv=0.7)
place(bell(F6s, 1.6), 13.86, -33, 0.2, rv=0.6)

# --- logo: the gear decelerates and locks into place
tt = 14.86; dt = 0.085; ratchet = []
while dt > 0.011:
    tt -= dt; ratchet.append(tt); dt *= 0.80
ratchet = sorted(ratchet)
for k, t_ in enumerate(ratchet):
    place(detent(D6, 0.3 + 0.35 * k / len(ratchet), dur=0.25), t_, -29 + 5 * k / len(ratchet), 0, rs=0.15)
place(whoosh(0.45, 500, 3800, 0.95), 14.41, -27, 0, rv=0.3)
place(rev(chord([D4, A4, D5, F5s], 1.0)), 14.86 - 1.0, -27, 0, rv=0.3)
place(detent(D5, 1.0, wood=0.8), 14.86, -18, 0, rs=0.25)
place(thump(95, 50, 0.3), 14.86, -25, 0)
place(chord([D4, A4, D5, E5, F5s], 3.6, 0.8), 14.87, -22.5, 0, rv=0.9, rs=0.15)
place(bell(A6, 1.6), 14.93, -33, 0.2, rv=0.6)
place(bell(D6, 1.8), 15.02, -32, -0.2, rv=0.6)

# --- credit tag pops in
place(pop(F5s), 15.71, -27, 0, rs=0.25)
place(detent(D6, 0.5), 15.73, -29, 0.05, rs=0.2)
place(bell(A6, 1.4), 15.74, -33, 0.1, rv=0.55)


# ================================================================== DEPTH LAYER (low, soft, warm)
D3, G3, A3_, D4_ = 146.83, 196.0, 220.0, 293.66
F3s = 185.0

def tock(f, dur=0.35):
    """Warm rounded 'thock': low sine with tiny pitch drop + woody puff, no sharp edge."""
    n = int(dur * sr); t = np.arange(n) / sr
    att = np.sin(0.5 * np.pi * np.clip(t / 0.003, 0, 1)) ** 2
    fr = f * (1 + 0.35 * np.exp(-t / 0.02))
    s = np.sin(2 * np.pi * np.cumsum(fr) / sr) * np.exp(-t / 0.08)
    s += 0.30 * np.sin(2 * np.pi * np.cumsum(fr * 2) / sr) * np.exp(-t / 0.04)
    s += bp(rng.standard_normal(n), 350, 1400) * np.exp(-t / 0.006) * 0.25
    return norm(lp(s * att, 1800))

def bloom(f, dur=2.6, attack=0.28):
    n = int(dur * sr); t = np.arange(n) / sr
    env = np.sin(0.5 * np.pi * np.clip(t / attack, 0, 1)) ** 2 * np.exp(-np.clip(t - attack, 0, None) / (dur * 0.35))
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t + 0.6) + 0.1 * np.sin(2 * np.pi * 3 * f * t)
    return norm(lp(s * env, 900))

# opening: pill + mascot get a soft body underneath
place(tock(D3), 0.90, -27, 0, rs=0.15)
place(tock(A3_), 1.45, -27, 0, rs=0.15)
place(tock(G3, 0.3), 1.77, -33, 0, rs=0.12)
# blue screen: each typed word ends with a low 'lock' that climbs like the high one
place(tock(D3), 2.90, -28, 0, rs=0.15)
place(tock(A3_), 3.78, -28, 0, rs=0.15)
place(tock(D4_), 4.76, -28, 0, rs=0.15)
for tt in np.linspace(3.44, 3.74, 3): place(tock(G3, 0.2), float(tt), -37, 0, rs=0.1)
for tt in np.linspace(4.50, 4.72, 2): place(tock(A3_, 0.2), float(tt), -37, 0, rs=0.1)
# cloud: warm bloom under the swell
place(bloom(D3, 2.2, 0.55), 4.90, -26, 0, rv=0.25)
# old way (neutral, softer, lower)
place(tock(F3s, 0.4), 6.47, -28, 0, rs=0.2)
place(tock(D3, 0.3), 6.74, -34, 0, rs=0.15)
# seven apps: three low bubbles under the tile plinks
for tt, f in [(7.16, D3), (7.30, A3_), (7.43, D4_)]:
    place(tock(f, 0.3), tt, -31, 0, rs=0.15)
place(bloom(D3 * 2 / 2, 1.8, 0.2), 7.40, -30, 0, rv=0.25)
# app grid + cursor + drop into the pill
place(tock(G3), 8.17, -28, 0, rs=0.15)
place(tock(A3_), 9.30, -28, 0.2, rs=0.15)
place(tock(D3, 0.4), 9.62, -29, 0.3, rs=0.15)
place(tock(D3, 0.45), 10.27, -25, -0.1, rs=0.2)
place(bloom(A3_, 1.4, 0.12), 10.27, -33, 0, rv=0.2)
# typing: a soft low pulse under every third character (adds weight without clutter)
for i in range(0, len(txt), 3):
    tt = 11.25 + i * (0.70 / (len(txt) - 1))
    place(tock(float(rng.choice([D3, G3, A3_])), 0.15), tt, -37, -0.2 + 0.4 * i / len(txt), rs=0.08)
# send + transfer ratchet gets a low heartbeat that speeds up
place(tock(D3), 12.66, -28, 0, rs=0.15)
for pc in np.arange(7.5, 100, 7.5):
    tt = float(np.interp(pc, prog_p, prog_t))
    place(tock(D3 * (1 + pc / 200), 0.15), tt, -35 + 4 * pc / 100, 0, rs=0.08)
place(bloom(A3_ / 2 * 2, 2.6, 0.2), 13.70, -28, 0, rv=0.3)
# logo lock: warm D bloom under the chord
place(bloom(D3, 3.2, 0.3), 14.80, -26, 0, rv=0.3)
place(tock(A3_, 0.4), 15.73, -31, 0, rs=0.2)

# pad bed
pad = build_pad()
dry[:, 0] += pad * db(-23); dry[:, 1] += pad * db(-23)
rvb += pad * db(-40)

# reverbs
from scipy.signal import fftconvolve
irL, irR = make_ir(2.0, 0.014, 11), make_ir(2.0, 0.019, 12)
sL, sR = make_ir(0.28, 0.004, 21, 0.7), make_ir(0.28, 0.006, 22, 0.7)
wet = np.stack([fftconvolve(rvb, irL)[:NT] * 1.0 + fftconvolve(rsm, sL)[:NT] * 0.75,
                fftconvolve(rvb, irR)[:NT] * 1.0 + fftconvolve(rsm, sR)[:NT] * 0.75], axis=1)
mix = dry + wet

# master: tame lows/highs, soft fade to the end of the video
mix = hp(mix, 55)
mix = lp(mix, 14500)
mix = mix[:int(DUR * sr)]
n = len(mix); t = np.arange(n) / sr
fade = np.clip((DUR - 0.25 - t) / 0.9, 0, 1)
mix *= (np.sin(0.5 * np.pi * fade) ** 2)[:, None]
np.save('/home/claude/mix_raw.npy', mix)
wf.write('/home/claude/mix_raw.wav', sr, mix.astype(np.float32))
print('rendered', mix.shape, 'peak', np.max(np.abs(mix)), 'rms dB', 20 * np.log10(np.sqrt((mix ** 2).mean())))
np.save('/home/claude/dry.npy', dry[:int(DUR*sr)]); np.save('/home/claude/wet.npy', wet[:int(DUR*sr)]); np.save('/home/claude/pad.npy', (pad*db(-30))[:int(DUR*sr)])
