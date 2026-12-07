"""Trilha baixinha + efeitos sonoros sintetizados (sem arquivo de terceiros) e mixagem com a narração.
Uso: python3 audio_mix.py narracao.mp3 eventos.json saida.wav
eventos.json: {"dur":58.4,"taps":[...],"tipos":[[t0,t1,nchars],...],"envio":[...],"resposta":[...],"cenas":[...],"final":t}
"""
import json, sys, subprocess
import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100
rng = np.random.default_rng(7)


def env(n, a, d):
    """ataque linear a (s), decaimento exponencial d (s)"""
    t = np.arange(n) / SR
    e = np.exp(-t / d)
    na = max(1, int(a * SR))
    e[:na] *= np.linspace(0, 1, na)
    return e


def lp(x, f):
    return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)


def hp(x, f):
    return sosfilt(butter(2, f, "high", fs=SR, output="sos"), x)


def nota(f, dur, a=0.005, d=0.6, harm=(1, .35, .12)):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(h * np.sin(2 * np.pi * f * (k + 1) * t) for k, h in enumerate(harm))
    return s * env(n, a, d)


def midi(m):
    return 440 * 2 ** ((m - 69) / 12)


# ---------- trilha: piano elétrico suave + pad, 72 bpm ----------
def trilha(dur):
    out = np.zeros(int((dur + 3) * SR))
    beat = 60 / 72
    # Fmaj7, Em7, Dm7, Cmaj7  (graves e notas do acorde)
    prog = [(41, [65, 69, 72, 76]), (40, [64, 67, 71, 74]), (38, [62, 65, 69, 72]), (36, [60, 64, 67, 71])]
    arp = [0, 2, 1, 3, 2, 1, 3, 2]
    t = 0.0; i = 0
    while t < dur + 1:
        raiz, ac = prog[i % 4]
        bar = 4 * beat
        k = int(t * SR)
        # pad (ataque lento)
        n = int(bar * 1.1 * SR)
        tt = np.arange(n) / SR
        pad = sum(np.sin(2 * np.pi * midi(m - 12) * tt + j) + .5 * np.sin(2 * np.pi * midi(m - 12) * 1.003 * tt) for j, m in enumerate(ac[:3]))
        pe = np.minimum(1, tt / 0.8) * np.minimum(1, (bar * 1.1 - tt) / 0.5)
        seg = 0.05 * pad * pe
        if k < len(out): out[k:k + n] += seg[: len(out) - k]
        # baixo
        for b in (0, 2):
            kb = int((t + b * beat) * SR)
            s = 0.22 * nota(midi(raiz), beat * 1.8, a=0.02, d=0.9, harm=(1, .15))
            if kb < len(out): out[kb:kb + len(s)] += s[: len(out) - kb]
        # arpejo em colcheias
        for j, idx in enumerate(arp):
            ka = int((t + j * beat / 2) * SR)
            s = 0.09 * nota(midi(ac[idx]), 1.2, a=0.004, d=0.45)
            if ka < len(out): out[ka:ka + len(s)] += s[: len(out) - ka]
        t += bar; i += 1
    out = lp(out, 3200)[: int(dur * SR)]
    fi, fo = int(1.2 * SR), int(2.5 * SR)
    out[:fi] *= np.linspace(0, 1, fi); out[-fo:] *= np.linspace(1, 0, fo)
    return out / (np.abs(out).max() + 1e-9)


# ---------- efeitos ----------
def toque():
    n = int(0.09 * SR)
    clic = hp(rng.standard_normal(n), 2500) * env(n, 0.0005, 0.006)
    blip = nota(1350, 0.09, a=0.001, d=0.025, harm=(1,))
    return 0.35 * clic + 0.5 * blip


def tecla():
    n = int(0.04 * SR)
    s = hp(rng.standard_normal(n), 1800) * env(n, 0.0005, 0.004)
    return 0.25 * s * rng.uniform(0.7, 1.0)


def envio():
    d = 0.16; n = int(d * SR); t = np.arange(n) / SR
    f = 500 + 1100 * (t / d) ** 1.5
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.01, 0.06)
    return 0.45 * s


def resposta():
    a = nota(midi(84), 0.6, a=0.003, d=0.18, harm=(1, .2))
    b = nota(midi(88), 0.7, a=0.003, d=0.25, harm=(1, .2))
    out = np.zeros(int(0.85 * SR)); out[: len(a)] += a; k = int(0.11 * SR); out[k:k + len(b)] += b
    return 0.38 * out


def transicao():
    d = 0.5; n = int(d * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n)
    # varredura de filtro passa-banda simples: mistura de lp crescente
    s = lp(x, 900) * np.sin(np.pi * t / d) ** 2
    return 0.22 * s


def final():
    out = np.zeros(int(2.4 * SR))
    for j, m in enumerate((72, 76, 79, 84)):
        s = nota(midi(m), 2.0, a=0.004, d=0.9, harm=(1, .25))
        k = int(j * 0.07 * SR); out[k:k + len(s)] += 0.16 * s
    return out


def chamada():
    """toque de telefone suave: dois tons curtos"""
    d = 0.9; n = int(d * SR); t = np.arange(n) / SR
    s = (np.sin(2*np.pi*440*t) + np.sin(2*np.pi*480*t)) * 0.5
    g = ((t % 0.45) < 0.32).astype(float) * env(n, 0.01, 0.5)
    return 0.22 * lp(s * g, 2000)


def coloca(trilha_sfx, s, t):
    k = int(t * SR)
    if k >= len(trilha_sfx): return
    trilha_sfx[k:k + len(s)] += s[: len(trilha_sfx) - k]


def main():
    narr, ev, saida = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3]
    dur = ev["dur"]
    sfx = np.zeros(int(dur * SR))
    for t in ev["taps"]: coloca(sfx, toque(), t)
    for t0, t1, nch in ev["tipos"]:
        for i in range(1, nch + 1):
            coloca(sfx, tecla(), t0 + (i - 0.5) / nch * (t1 - t0))
    for t in ev["envio"]: coloca(sfx, envio(), t)
    for t in ev["resposta"]: coloca(sfx, resposta(), t)
    for t in ev["cenas"]: coloca(sfx, transicao(), t - 0.15)
    for t in ev.get("chamada", []): coloca(sfx, chamada(), t)
    coloca(sfx, final(), ev["final"])
    mus = trilha(dur)
    # narração decodificada
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", narr, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    voz = np.frombuffer(raw, dtype=np.float32).astype(np.float64)
    voz = np.pad(voz, (0, max(0, len(sfx) - len(voz))))[: len(sfx)]
    # ducking: trilha abaixa sob a voz
    envv = np.sqrt(np.maximum(lp(voz ** 2, 4), 0))
    envv = envv / (envv.max() + 1e-9)
    duck = 1 - 0.7 * np.clip(envv * 4, 0, 1)
    vpk = np.abs(voz).max() + 1e-9
    # trilha ~18 dB abaixo da voz (manual de operação §4)
    mix = voz / vpk * 0.9 + mus * 0.055 * duck + sfx * 0.5
    mix = mix / (np.abs(mix).max() + 1e-9) * 0.95
    st = np.stack([mix, mix], 1).astype(np.float32)
    import wave
    with wave.open(saida, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
    print("ok", saida)


if __name__ == "__main__":
    main()
