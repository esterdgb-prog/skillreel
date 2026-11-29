"""Synthesize the SFX track for the edit timeline -> segs/sfx.wav (48k stereo)."""
import numpy as np, wave
import scenes
from lib import S, FPS

SR = 48000
rng = np.random.default_rng(7)


def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)


def bandnoise(n, lo, hi):
    x = rng.standard_normal(n)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, n)


def whoosh(dur=0.32):
    n = int(dur * SR); t = np.arange(n) / n
    x = np.zeros(n)
    # sweep: sum of bands whose gain follows a moving centre
    for c in np.geomspace(300, 6000, 14):
        b = bandnoise(n, c * 0.8, c * 1.25)
        centre = 600 * (10 ** (np.sin(np.pi * t) * 1.0))
        g = np.exp(-((np.log(c) - np.log(centre)) ** 2) / 0.5)
        x += b * g
    x *= np.sin(np.pi * t) ** 1.5
    return x / (np.abs(x).max() + 1e-9)


def ding():
    n = int(0.9 * SR); t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * 1318.5 * t) * 0.6 + np.sin(2 * np.pi * 1975.5 * t) * 0.35 * np.exp(-t / 0.25)
         + np.sin(2 * np.pi * 2637 * t) * 0.15 * np.exp(-t / 0.12))
    x *= env(n, 0.003, 0.28)
    return x / np.abs(x).max()


def pop():
    n = int(0.09 * SR); t = np.arange(n) / SR
    f = 900 * np.exp(-t / 0.03) + 300
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.025)
    return x / np.abs(x).max()


def pageflip():
    n = int(0.30 * SR); t = np.arange(n) / SR
    x = bandnoise(n, 1500, 9000)
    flutter = 0.55 + 0.45 * np.sin(2 * np.pi * (28 - 40 * t) * t) ** 2
    x *= flutter * np.sin(np.pi * np.clip(t / 0.30, 0, 1)) ** 0.8
    snap = bandnoise(int(0.04 * SR), 400, 4000) * env(int(0.04 * SR), 0.001, 0.012)
    x[-len(snap):] += snap * 1.5
    return x / np.abs(x).max()


# local-time events per scene (seconds), gain
EVENTS = {
    "S1Side": [(0.45, "pop", .35), (1.55, "ding", .30)],
    "S2Back": [(0.12, "pop", .35), (1.22, "ding", .30)],
    "S3Arm": [(1.05, "ding", .30)],
    "S4Chest": [(0.30, "pop", .35), (0.95, "ding", .30)],
    "S5Front": [(1.45, "ding", .30)],
    "S6Chest": [],
    "S7Point": [(0.28, "flip", .55)],
}
BANK = {"pop": pop(), "ding": ding(), "flip": pageflip(), "whoosh": whoosh()}

durs = [int(round(c.dur * FPS)) / FPS for c in scenes.SCENES]
total = sum(durs)
mix = np.zeros((int(total * SR) + SR, 2))


def place(t, snd, g, pan=0.0):
    i = int(t * SR)
    if i < 0:
        snd = snd[-i:]; i = 0
    seg = snd[: len(mix) - i] * g
    mix[i:i + len(seg), 0] += seg * (1 - pan)
    mix[i:i + len(seg), 1] += seg * (1 + pan)


t0 = 0.0
for k, (cls, d) in enumerate(zip(scenes.SCENES, durs)):
    if k > 0:
        place(t0 - 0.16, BANK["whoosh"], 0.32, pan=(-0.25 if k % 2 else 0.25))
    for lt, name, g in EVENTS[cls.__name__]:
        place(t0 + lt, BANK[name], g)
    t0 += d
mix = mix[: int(total * SR)]
mix = np.tanh(mix * 1.2) / np.tanh(1.2)
pcm = (np.clip(mix, -1, 1) * 32000).astype(np.int16)
with wave.open(f"{S}/segs/sfx.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("sfx total", round(total, 3), "s; cuts at", np.round(np.cumsum(durs)[:-1], 3))
