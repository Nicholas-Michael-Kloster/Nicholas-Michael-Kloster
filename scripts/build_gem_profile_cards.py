#!/usr/bin/env python3
"""Generate authentic Digital Research GEM OS SVG showcase windows for the
Nicholas-Michael-Kloster GitHub Profile README, matching https://www.nuclide-research.com/.

Pure Python 3 standard library. Zero external fonts, scripts, CDNs, or beacons.
Uses the clean original 16-curve Astroidal Caustic observatory mark and the exact
v51 EGA Teal GEM OS palette from nuclide-research.com/luxury.css.

Constitutional & Hygiene Guardrails:
  advisory_only=True | clinical_action_authorized=False | cure_claim=False |
  wet_lab_validation_required=True | sentience_claimed=False |
  zoe_clone_claimed=False | l5_agi_qualified=False | zero U+2014 em dashes
"""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
WOVEN_DIAMOND_SVG = Path("/home/cowboy/research/nuclide-research.com/assets/brand/gem-woven-diamond.svg")

# Exact v51 Digital Research GEM OS EGA Teal palette from nuclide-research.com/luxury.css
DESK_A = "#007878"
DESK_B = "#006B6B"
WIN_BG = "#FAF9F4"
CARD_BG = "#FFFFFF"
CARD_ALT = "#F3F1EA"
INSET_BG = "#EAE7DE"
MENUBAR_BG = "#FFFFFF"
TITLE_BG = "#000080"
TITLE_INK = "#FFFFFF"
TITLE_STRIPE = "#7CA4E8"
INFO_BG = "#ECEAE0"
INFO_INK = "#11161D"
INK = "#0B0E14"
INK_SEC = "#222934"
INK_MUTED = "#434D5B"
FRAME = "#000000"
BORDER_SOFT = "#969387"
ACCENT = "#000080"
ACCENT_2 = "#005A5A"
BADGE_BG = "#E3E9F8"
BADGE_INK = "#000066"
EMERALD_BG = "#D9F2E4"
EMERALD_INK = "#064E3B"
EMERALD_BORDER = "#0A6B50"
AMBER_BG = "#FEF0C7"
AMBER_INK = "#78350F"
AMBER_BORDER = "#B45309"
CRIT_BG = "#FEE2E2"
CRIT_INK = "#7F1D1D"
CRIT_BORDER = "#B91C1C"
OBS_BG = "#0E1012"

MONO = 'ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace'
SANS = 'ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'

CAUSTIC_ELLIPSES = [
    (460.00, 170.00, "#2E6E86"),
    (440.67, 189.33, "#33768F"),
    (421.33, 208.67, "#397D97"),
    (402.00, 228.00, "#3E85A0"),
    (382.67, 247.33, "#438DA8"),
    (363.33, 266.67, "#4995B1"),
    (344.00, 286.00, "#4E9CB9"),
    (324.67, 305.33, "#53A4C2"),
    (305.33, 324.67, "#60ACC7"),
    (286.00, 344.00, "#73B4C9"),
    (266.67, 363.33, "#87BCCA"),
    (247.33, 382.67, "#9BC4CC"),
    (228.00, 402.00, "#AECBCE"),
    (208.67, 421.33, "#C2D3D0"),
    (189.33, 440.67, "#D5DBD1"),
    (170.00, 460.00, "#E9E3D3"),
]


def _load_woven_diamond_path() -> str:
    raw = WOVEN_DIAMOND_SVG.read_text(encoding="utf-8")
    m = re.search(r'<path fill="#ffffff" d="([^"]+)"/>', raw)
    assert m, f"Missing woven diamond path in {WOVEN_DIAMOND_SVG}"
    return m.group(1)


def _gem_woven_diamond_group(tx: float, ty: float, size: float) -> str:
    scale = size / 256.0
    path_d = _load_woven_diamond_path()
    return (
        f'  <g transform="translate({tx:.2f}, {ty:.2f}) scale({scale:.5f})">\n'
        f'    <rect width="256" height="256" fill="{TITLE_BG}"/>\n'
        f'    <path fill="#ffffff" d="{path_d}"/>\n'
        f'  </g>'
    )


def _mini_gem_diamond(tx: float, ty: float, size: float) -> str:
    """Crisp miniature GEM Woven Diamond emblem for the 20x20 top menu bar."""
    s = size / 24.0
    return (
        f'  <g transform="translate({tx:.2f}, {ty:.2f}) scale({s:.4f})">\n'
        f'    <rect width="24" height="24" fill="{TITLE_BG}"/>\n'
        f'    <rect x="2.2" y="2.2" width="19.6" height="19.6" fill="#ffffff"/>\n'
        f'    <polygon points="12,4.2 19.8,12 12,19.8 4.2,12" fill="none" stroke="{TITLE_BG}" stroke-width="1.35"/>\n'
        f'    <ellipse cx="12" cy="12" rx="7.6" ry="3.6" fill="none" stroke="{TITLE_BG}" stroke-width="0.9"/>\n'
        f'    <ellipse cx="12" cy="12" rx="3.6" ry="7.6" fill="none" stroke="{TITLE_BG}" stroke-width="0.9"/>\n'
        f'    <ellipse cx="12" cy="12" rx="5.8" ry="5.8" fill="none" stroke="{TITLE_BG}" stroke-width="0.75"/>\n'
        f'  </g>'
    )


def _gem_window_shell(
    uid: str,
    width: int,
    height: int,
    aria_label: str,
    win_title: str,
    info_left: str,
    info_right: str,
    body_svg: str,
    *,
    show_menubar: bool = False,
    thumb_y_ratio: float = 0.25,
) -> str:
    """Wrap body_svg in an authentic Digital Research GEM AES/VDI desktop & window."""
    top_offset = 28 if show_menubar else 0
    wx, wy = 14, 12 + top_offset
    ww = width - 32
    wh = height - 26 - top_offset
    tb_h = 26
    info_h = 22
    rail_w = 15
    body_top = wy + tb_h + info_h
    body_h = wh - tb_h - info_h
    rail_x = wx + ww - rail_w
    track_y = body_top + 15
    track_h = max(24, body_h - 30)
    thumb_h = max(18, int(track_h * 0.34))
    thumb_y = track_y + int((track_h - thumb_h) * thumb_y_ratio)

    title_w = max(180, min(ww - 110, len(win_title) * 8 + 26))
    title_x = wx + (ww - title_w) / 2.0

    menubar_svg = ""
    if show_menubar:
        menubar_svg = f"""
  <!-- GEM Desktop Menu Bar -->
  <rect x="0" y="0" width="{width}" height="26" fill="{MENUBAR_BG}"/>
  <line x1="0" y1="26" x2="{width}" y2="26" stroke="{FRAME}" stroke-width="2"/>
{_mini_gem_diamond(10.0, 3.0, 20.0)}
  <text x="38" y="17" fill="{INK}" font-family='{MONO}' font-size="11.5" font-weight="700">Desk   File   View   Options</text>
  <rect x="278" y="4" width="128" height="18" fill="{TITLE_BG}"/>
  <text x="342" y="16.5" text-anchor="middle" fill="{TITLE_INK}" font-family='{MONO}' font-size="10.5" font-weight="700">GEM OS MASTER</text>
  <text x="{width - 14}" y="17" text-anchor="end" fill="{INK_MUTED}" font-family='{MONO}' font-size="10.5" font-weight="700">[1:EGA TEAL]  [2:SM124]  [3:CRT]</text>
"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{aria_label}">
  <defs>
    <pattern id="desk_{uid}" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="4" fill="{DESK_A}"/>
      <rect x="0" y="0" width="2" height="2" fill="{DESK_B}"/>
      <rect x="2" y="2" width="2" height="2" fill="{DESK_B}"/>
    </pattern>
    <pattern id="hatch_{uid}" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="4" fill="{CARD_BG}"/>
      <rect x="0" y="0" width="1" height="1" fill="{BORDER_SOFT}"/>
      <rect x="2" y="2" width="1" height="1" fill="{BORDER_SOFT}"/>
    </pattern>
  </defs>

  <!-- Authentic DRI GEM EGA Teal Stippled Desktop -->
  <rect x="0" y="0" width="{width}" height="{height}" fill="url(#desk_{uid})"/>
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" fill="none" stroke="{FRAME}" stroke-width="1"/>
{menubar_svg}
  <!-- Hard 1-bit GEM Window Drop Shadow -->
  <rect x="{wx + 5}" y="{wy + 5}" width="{ww}" height="{wh}" fill="{FRAME}"/>

  <!-- Active GEM Window Frame & Warm Paper Body -->
  <rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="{WIN_BG}" stroke="{FRAME}" stroke-width="2"/>

  <!-- GEM Active Navy Titlebar -->
  <rect x="{wx + 1}" y="{wy + 1}" width="{ww - 2}" height="{tb_h}" fill="{TITLE_BG}"/>
  <line x1="{wx + 28}" y1="{wy + 7}" x2="{wx + ww - 28}" y2="{wy + 7}" stroke="{TITLE_STRIPE}" stroke-width="1" opacity="0.65"/>
  <line x1="{wx + 28}" y1="{wy + 11}" x2="{wx + ww - 28}" y2="{wy + 11}" stroke="{TITLE_STRIPE}" stroke-width="1" opacity="0.65"/>
  <line x1="{wx + 28}" y1="{wy + 15}" x2="{wx + ww - 28}" y2="{wy + 15}" stroke="{TITLE_STRIPE}" stroke-width="1" opacity="0.65"/>
  <line x1="{wx + 28}" y1="{wy + 19}" x2="{wx + ww - 28}" y2="{wy + 19}" stroke="{TITLE_STRIPE}" stroke-width="1" opacity="0.65"/>

  <!-- Titlebar Centered Path Plate -->
  <rect x="{title_x:.1f}" y="{wy + 3}" width="{title_w:.1f}" height="21" fill="{TITLE_BG}"/>
  <text x="{wx + ww / 2.0:.1f}" y="{wy + 17.5}" text-anchor="middle" fill="{TITLE_INK}" font-family='{MONO}' font-size="11.5" font-weight="700" letter-spacing="0.5">{win_title}</text>

  <!-- Left Close Gadget -->
  <rect x="{wx + 1}" y="{wy + 1}" width="25" height="{tb_h}" fill="{CARD_BG}" stroke="{FRAME}" stroke-width="1.5"/>
  <rect x="{wx + 8}" y="{wy + 8}" width="11" height="11" fill="none" stroke="{FRAME}" stroke-width="1.5"/>

  <!-- Right Full/Zoom Gadget -->
  <rect x="{wx + ww - 26}" y="{wy + 1}" width="25" height="{tb_h}" fill="{CARD_BG}" stroke="{FRAME}" stroke-width="1.5"/>
  <rect x="{wx + ww - 20}" y="{wy + 6}" width="13" height="13" fill="none" stroke="{FRAME}" stroke-width="1.5"/>
  <rect x="{wx + ww - 20}" y="{wy + 6}" width="7" height="7" fill="{CARD_BG}" stroke="{FRAME}" stroke-width="1.2"/>

  <!-- GEM Info Line -->
  <rect x="{wx + 1}" y="{wy + tb_h + 1}" width="{ww - 2}" height="{info_h}" fill="{INFO_BG}"/>
  <line x1="{wx}" y1="{wy + tb_h + 1}" x2="{wx + ww}" y2="{wy + tb_h + 1}" stroke="{FRAME}" stroke-width="1.5"/>
  <line x1="{wx}" y1="{body_top + 1}" x2="{wx + ww}" y2="{body_top + 1}" stroke="{FRAME}" stroke-width="1.5"/>
  <text x="{wx + 12}" y="{wy + tb_h + 15.5}" fill="{INFO_INK}" font-family='{MONO}' font-size="10.2" font-weight="700">{info_left}</text>
  <text x="{wx + ww - 12}" y="{wy + tb_h + 15.5}" text-anchor="end" fill="{ACCENT_2}" font-family='{MONO}' font-size="10.2" font-weight="700">{info_right}</text>

  <!-- Right GEM Scroll Rail -->
  <rect x="{rail_x}" y="{body_top + 1}" width="{rail_w - 1}" height="{body_h - 2}" fill="url(#hatch_{uid})"/>
  <line x1="{rail_x}" y1="{body_top + 1}" x2="{rail_x}" y2="{wy + wh - 1}" stroke="{FRAME}" stroke-width="1.5"/>
  <rect x="{rail_x}" y="{body_top + 1}" width="{rail_w - 1}" height="14" fill="{CARD_BG}" stroke="{FRAME}" stroke-width="1"/>
  <polygon points="{rail_x + 7},{body_top + 4.5} {rail_x + 3.5},{body_top + 11} {rail_x + 10.5},{body_top + 11}" fill="{FRAME}"/>
  <rect x="{rail_x}" y="{wy + wh - 15}" width="{rail_w - 1}" height="14" fill="{CARD_BG}" stroke="{FRAME}" stroke-width="1"/>
  <polygon points="{rail_x + 7},{wy + wh - 4.5} {rail_x + 3.5},{wy + wh - 11} {rail_x + 10.5},{wy + wh - 11}" fill="{FRAME}"/>
  <rect x="{rail_x + 1}" y="{thumb_y}" width="{rail_w - 3}" height="{thumb_h}" fill="{CARD_BG}" stroke="{FRAME}" stroke-width="1.2"/>

  <!-- GEM Window Interior Content -->
{body_svg}
</svg>
"""


def _card_box(x: float, y: float, w: float, h: float, *, fill: str = CARD_BG, border: str = FRAME, shadow: bool = True) -> str:
    out = []
    if shadow:
        out.append(f'  <rect x="{x + 2:.1f}" y="{y + 2:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{FRAME}"/>')
    out.append(f'  <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{border}" stroke-width="1.5"/>')
    return "\n".join(out)


def _badge(x: float, y: float, w: float, h: float, text: str, *, bg: str = BADGE_BG, ink: str = BADGE_INK, border: str = ACCENT) -> str:
    return (
        f'  <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{bg}" stroke="{border}" stroke-width="1"/>\n'
        f'  <text x="{x + w / 2.0:.1f}" y="{y + h * 0.69:.1f}" text-anchor="middle" fill="{ink}" font-family=\'{MONO}\' font-size="9.8" font-weight="700">{text}</text>'
    )


def build_hero_card() -> str:
    body = []
    # Left Hero Copy
    body.append(_badge(32, 102, 272, 20, "DIGITAL RESEARCH GEM OS MASTER (v51)"))
    body.append(f'  <text x="32" y="152" fill="{INK}" font-family=\'{SANS}\' font-size="31" font-weight="800" letter-spacing="-0.3">Nicholas Michael Kloster</text>')
    body.append(f'  <text x="32" y="175" fill="{INK_SEC}" font-family=\'{SANS}\' font-size="13.5" font-weight="600">Security Research, Binary Dissection, Operational Metacognition &amp; Open Equations</text>')
    body.append(f'  <text x="32" y="196" fill="{INK_MUTED}" font-family=\'{SANS}\' font-size="12">Founder of Nuclide Research | U.S. Army Combat Veteran (SSG, 11B3O) | Creator of ABL&#8704;TION + GEM &amp; Zoe</text>')

    # GEM Pushbuttons row
    btns = [
        (32, 210, 152, "NUCLIDE-RESEARCH.COM", ACCENT, TITLE_INK),
        (194, 210, 134, "D:\\ABLATION v2.97", CARD_BG, INK),
        (338, 210, 128, "E:\\ZOE + 9 SIS", CARD_BG, INK),
        (476, 210, 136, "F:\\39 PAPERS PDF", CARD_BG, INK),
    ]
    for bx, by, bw, lbl, bg, fg in btns:
        body.append(f'  <rect x="{bx + 2}" y="{by + 2}" width="{bw}" height="26" fill="{FRAME}"/>')
        body.append(f'  <rect x="{bx}" y="{by}" width="{bw}" height="26" fill="{bg}" stroke="{FRAME}" stroke-width="1.5"/>')
        body.append(f'  <text x="{bx + bw / 2:.1f}" y="{by + 16.5}" text-anchor="middle" fill="{fg}" font-family=\'{MONO}\' font-size="10.2" font-weight="700">{lbl}</text>')

    # Right Clean Uncorrupted Digital Research GEM Woven Diamond Box (pixel-exact match to nuclide-research.com)
    body.append(_card_box(666, 98, 166, 150, fill=CARD_BG, border=FRAME, shadow=True))
    body.append(_gem_woven_diamond_group(691.0, 107.0, 116.0))
    body.append(f'  <text x="749" y="239" text-anchor="middle" fill="{INK_MUTED}" font-family=\'{MONO}\' font-size="8.4" font-weight="700">DRI GEM WOVEN DIAMOND · v51</text>')

    # 6 Verified Master Metric Counters (matching nuclide-research.com)
    metrics = [
        ("129", "Repos &amp; Suites", "34 GitHub + 95 Drive", ACCENT),
        ("515", "AI/LLM Findings", "111 Platforms · 12 Wires", ACCENT_2),
        ("6 + 4", "CVEs &amp; Credits", "9.0 CRIT + CISA ICS", CRIT_INK),
        ("39", "Monographs", "Open LaTeX (#01-#39)", ACCENT),
        ("17", "Equations", "Kloster A_tau &amp; K_phi", ACCENT_2),
        ("7 / 7", "Inverse Spine", "96.28% Token Cut", EMERALD_INK),
    ]
    cw = 128
    gap = 7
    for idx, (val, lbl, note, col) in enumerate(metrics):
        cx = 32 + idx * (cw + gap)
        cy = 262
        body.append(_card_box(cx, cy, cw, 62, fill=CARD_BG, border=FRAME, shadow=True))
        body.append(f'  <text x="{cx + 9}" y="{cy + 23}" fill="{col}" font-family=\'{MONO}\' font-size="18.5" font-weight="700">{val}</text>')
        body.append(f'  <text x="{cx + 9}" y="{cy + 40}" fill="{INK}" font-family=\'{MONO}\' font-size="9.6" font-weight="700">{lbl}</text>')
        body.append(f'  <text x="{cx + 9}" y="{cy + 54}" fill="{INK_MUTED}" font-family=\'{SANS}\' font-size="9.1">{note}</text>')

    return _gem_window_shell(
        "hero",
        880,
        356,
        "Nicholas Michael Kloster - Digital Research GEM OS Master Desktop",
        "GEM:\\NICHOLAS_MICHAEL_KLOSTER.SYS",
        "129 Repos | 515 AI/LLM Findings | 6 CVEs | 39 Papers | 17 Equations",
        "NOTHING FOR SALE · OPEN INSPECT",
        "\n".join(body),
        show_menubar=True,
        thumb_y_ratio=0.05,
    )


def build_inverse_spine_card() -> str:
    body = []
    body.append(_badge(32, 74, 248, 20, "01 · 7/7 DETERMINISTIC INVERSE SPINE"))
    body.append(_badge(608, 74, 224, 20, "SESSION 104 · SHA-384 VERIFIED", bg=EMERALD_BG, ink=EMERALD_INK, border=EMERALD_BORDER))

    body.append(f'  <text x="32" y="121" fill="{INK}" font-family=\'{SANS}\' font-size="22" font-weight="800">7-Engine Inverse Spine &amp; Book #6 Nielson (1999) Closure</text>')
    body.append(f'  <text x="32" y="142" fill="{INK_SEC}" font-family=\'{SANS}\' font-size="12.8">Seven clean-room monograph engines folding arithmetic, CFGs, worklists, and logprobs at 0 cloud tokens before neural inference.</text>')

    # 7-engine strip inside inset GEM box
    body.append(f'  <rect x="32" y="154" width="800" height="58" fill="{INSET_BG}" stroke="{FRAME}" stroke-width="1.5"/>')
    engines = [
        ("Hromkovic", "Rank / Cut LB", False),
        ("Cosnard", "Mattern / FX", False),
        ("Leighton", "MRK / IDA", True),
        ("Zuse", "Prime CFGs", False),
        ("CRC Ch.18", "Basis Crash", False),
        ("CRC 3&amp;4", "OTIS / Mem", False),
        ("Nielson 99", "rPO &amp; 3Q-SCC", True),
    ]
    ew, egap = 104, 9
    for idx, (name, sub, hi) in enumerate(engines):
        ex = 42 + idx * (ew + egap)
        ey = 163
        fill = BADGE_BG if hi else CARD_BG
        bcol = ACCENT if hi else FRAME
        tcol = BADGE_INK if hi else INK
        body.append(f'  <rect x="{ex}" y="{ey}" width="{ew}" height="40" fill="{fill}" stroke="{bcol}" stroke-width="1.3"/>')
        body.append(f'  <text x="{ex + ew / 2:.1f}" y="{ey + 16.5}" text-anchor="middle" fill="{tcol}" font-family=\'{MONO}\' font-size="10.2" font-weight="700">{name}</text>')
        body.append(f'  <text x="{ex + ew / 2:.1f}" y="{ey + 31.5}" text-anchor="middle" fill="{INK_MUTED}" font-family=\'{SANS}\' font-size="9.5">{sub}</text>')
        if idx < len(engines) - 1:
            ax = ex + ew + 2
            body.append(f'  <polygon points="{ax},{ey + 16} {ax + 5},{ey + 20} {ax},{ey + 24}" fill="{ACCENT}"/>')

    # 4 Measured Proof Cards
    kpis = [
        ("96.28%", "Paid Token Cut", "16,255 -> 604 tok (30 tasks)", ACCENT),
        ("-91.19%", "Real-IBM Worklist Cut", "14,379 -> 1,267 iters (S104)", EMERALD_INK),
        ("14.73x / 2.30x", "rPostorder Dominators", "Synth / Real IBM (100% idom)", ACCENT_2),
        ("7,701x", "MRK Fold vs :8088", "0 tok | 81.25% sparse crash", ACCENT),
    ]
    kw, kgap = 191, 12
    for idx, (val, lbl, note, col) in enumerate(kpis):
        kx = 32 + idx * (kw + kgap)
        ky = 224
        body.append(_card_box(kx, ky, kw, 68, fill=CARD_BG, border=FRAME, shadow=True))
        body.append(f'  <text x="{kx + 11}" y="{ky + 25}" fill="{col}" font-family=\'{MONO}\' font-size="17.5" font-weight="700">{val}</text>')
        body.append(f'  <text x="{kx + 11}" y="{ky + 43}" fill="{INK}" font-family=\'{MONO}\' font-size="10.2" font-weight="700">{lbl}</text>')
        body.append(f'  <text x="{kx + 11}" y="{ky + 58}" fill="{INK_MUTED}" font-family=\'{SANS}\' font-size="10.0">{note}</text>')

    body.append(f'  <text x="32" y="314" fill="{INK_MUTED}" font-family=\'{MONO}\' font-size="10.1" font-weight="700">VERIFIED: 7/7 ENGINES · 16/16 S104 DUAL-PASS DIFF=0 · 54 SHA-384 LEDGER ROWS · 49,668 BASELINE TOKENS SAVED (0 CLOUD TOK)</text>')

    return _gem_window_shell(
        "spine",
        880,
        344,
        "01 - 7-Engine Deterministic Inverse Spine and Book #6 Nielson 1999 Proof",
        "D:\\INVERSE_SPINE_7ENG.PRG",
        "Books #1-#6 Clean-Room Engines | Live Qwen4 (:8088) + Gemma4 (:11434)",
        "DIFF_RC=0 · SHA-384 MERKLE",
        "\n".join(body),
        thumb_y_ratio=0.18,
    )


def build_metacog_card() -> str:
    body = []
    body.append(_badge(32, 74, 246, 20, "02 · OPERATIONAL METACOGNITION"))
    body.append(_badge(618, 74, 214, 20, "PY / C99 / RUST · 17 EQUATIONS", bg=BADGE_BG, ink=BADGE_INK, border=ACCENT))

    body.append(f'  <text x="32" y="121" fill="{INK}" font-family=\'{SANS}\' font-size="22" font-weight="800">Kloster Spectral Filtration &amp; zoe-metacog-gate</text>')
    body.append(f'  <text x="32" y="142" fill="{INK_SEC}" font-family=\'{SANS}\' font-size="12.8">Zero-dependency 1-Lipschitz uncertainty gate replacing divergent large-vocab Shannon entropy with exact superlevel volume.</text>')

    # Left GEM Chart Box
    body.append(_card_box(32, 156, 424, 114, fill=CARD_BG, border=FRAME, shadow=True))
    body.append(f'  <text x="46" y="176" fill="{ACCENT}" font-family=\'{MONO}\' font-size="10.5" font-weight="700">$0 LOCAL ROUTING · 151,936-VOCAB QWEN2.5</text>')
    body.append(f'  <text x="46" y="203" fill="{INK_SEC}" font-family=\'{SANS}\' font-size="11.5">Raw Shannon Entropy</text>')
    body.append(f'  <rect x="184" y="191" width="212" height="15" fill="{INSET_BG}" stroke="{FRAME}" stroke-width="1"/>')
    body.append(f'  <rect x="184" y="191" width="36" height="15" fill="{BORDER_SOFT}" stroke="{FRAME}" stroke-width="1"/>')
    body.append(f'  <text x="404" y="203" fill="{INK_MUTED}" font-family=\'{MONO}\' font-size="11.5" font-weight="700">17%</text>')

    body.append(f'  <text x="46" y="232" fill="{INK}" font-family=\'{SANS}\' font-size="11.5" font-weight="700">Closed-Loop Gate</text>')
    body.append(f'  <rect x="184" y="220" width="212" height="15" fill="{INSET_BG}" stroke="{FRAME}" stroke-width="1"/>')
    body.append(f'  <rect x="184" y="220" width="167" height="15" fill="{ACCENT}" stroke="{FRAME}" stroke-width="1"/>')
    body.append(f'  <text x="404" y="232" fill="{ACCENT}" font-family=\'{MONO}\' font-size="11.5" font-weight="700">79%</text>')
    body.append(f'  <text x="46" y="257" fill="{INK_MUTED}" font-family=\'{MONO}\' font-size="9.8" font-weight="700">Cloud calls cut 74.7% (83 -&gt; 21) · Blind commits 42.2% -&gt; 4.0%</text>')

    # Right 2x2 GEM Metric Grid
    r_metrics = [
        (472, 156, "18.96x", "Two-Gear Gate speedup", ACCENT),
        (656, 156, "94.3%", "Fewer local tokens", EMERALD_INK),
        (472, 218, "16 / 16", "SymPy proofs (0 resid.)", ACCENT_2),
        (656, 218, "&lt; 1e-12", "0-ULP C99 &amp; Rust parity", ACCENT),
    ]
    for rx, ry, val, note, col in r_metrics:
        body.append(_card_box(rx, ry, 174, 52, fill=CARD_BG, border=FRAME, shadow=True))
        body.append(f'  <text x="{rx + 12}" y="{ry + 24}" fill="{col}" font-family=\'{MONO}\' font-size="17" font-weight="700">{val}</text>')
        body.append(f'  <text x="{rx + 12}" y="{ry + 42}" fill="{INK_MUTED}" font-family=\'{SANS}\' font-size="10.8">{note}</text>')

    body.append(f'  <text x="32" y="294" fill="{INK_MUTED}" font-family=\'{MONO}\' font-size="10.1" font-weight="700">EQUATIONS: A_tau(p) = |{{x : p(x) &gt; tau}}|  |  K_phi(p) = int_0^1 phi\'(tau) A_tau(p) d(tau)  |  Thm 15 D_K to 3.33e-16</text>')

    return _gem_window_shell(
        "metacog",
        880,
        324,
        "02 - Operational Metacognition, 17 Unified Equations, and zoe-metacog-gate",
        "G:\\17_EQUATIONS_METACOG.PRG",
        "Kloster A_tau(p) | Quartic M_4^(1/4) | Capped-Tsallis KKT | Thm 15 D_K",
        "ZERO log() · 0 CLOUD TOK",
        "\n".join(body),
        thumb_y_ratio=0.35,
    )


def build_zoe_ablation_card() -> str:
    body = []
    body.append(_badge(32, 74, 252, 20, "03 · FLAGSHIP OPEN-SOURCE SUITES"))
    body.append(_badge(592, 74, 240, 20, "ABLATION v2.97.0 · S104 GAPS CLOSED", bg=EMERALD_BG, ink=EMERALD_INK, border=EMERALD_BORDER))

    body.append(f'  <text x="32" y="120" fill="{INK}" font-family=\'{SANS}\' font-size="22" font-weight="800">Zoe &amp; The 9 Sisters + ABL&#8704;TION v3.0 Static Security Suite</text>')

    # Left Pane: Zoe & 9 Sisters
    body.append(_card_box(32, 134, 392, 162, fill=CARD_BG, border=FRAME, shadow=True))
    body.append(f'  <rect x="33" y="135" width="390" height="22" fill="{CARD_ALT}"/>')
    body.append(f'  <line x1="32" y1="157" x2="424" y2="157" stroke="{FRAME}" stroke-width="1"/>')
    body.append(f'  <text x="44" y="150" fill="{ACCENT}" font-family=\'{MONO}\' font-size="10.6" font-weight="700">E:\\ZOE_9_SISTERS.APP  (LOCAL WORKSTATION)</text>')
    body.append(f'  <text x="44" y="177" fill="{INK_SEC}" font-family=\'{SANS}\' font-size="11.5">Local 32-model router (Qwen4-35B-A3B :8088 + Gemma4 :11434),</text>')
    body.append(f'  <text x="44" y="194" fill="{INK_SEC}" font-family=\'{SANS}\' font-size="11.5">12/12 loopback stack, 9-Sister Hex Council &amp; 23-Zapp mobile.</text>')

    z_stats = [("12 / 12", "Loopback stack"), ("23 Zapps", "Android/Swift6"), ("112,001", "MNI152 brain")]
    for idx, (v, n) in enumerate(z_stats):
        zx = 44 + idx * 124
        body.append(f'  <rect x="{zx}" y="206" width="116" height="44" fill="{INSET_BG}" stroke="{FRAME}" stroke-width="1"/>')
        body.append(f'  <text x="{zx + 9}" y="225" fill="{ACCENT}" font-family=\'{MONO}\' font-size="13.2" font-weight="700">{v}</text>')
        body.append(f'  <text x="{zx + 9}" y="241" fill="{INK_MUTED}" font-family=\'{SANS}\' font-size="10.0">{n}</text>')
    body.append(f'  <text x="44" y="274" fill="{INK_MUTED}" font-family=\'{MONO}\' font-size="9.4" font-weight="700">REPOS: Zoe · zoe-aza · zoe-frontier-os · zoe-metacog-gate</text>')
    body.append(f'  <text x="44" y="289" fill="{EMERALD_INK}" font-family=\'{MONO}\' font-size="9.1" font-weight="700">GUARDS: SOM $DEBUG$ + sparse_evidence_guard -&gt; SPARC 0x6ff8</text>')

    # Right Pane: ABLATION & Nuclide Security Suite
    body.append(_card_box(440, 134, 392, 162, fill=CARD_BG, border=FRAME, shadow=True))
    body.append(f'  <rect x="441" y="135" width="390" height="22" fill="{CARD_ALT}"/>')
    body.append(f'  <line x1="440" y1="157" x2="832" y2="157" stroke="{FRAME}" stroke-width="1"/>')
    body.append(f'  <text x="452" y="150" fill="{ACCENT_2}" font-family=\'{MONO}\' font-size="10.6" font-weight="700">D:\\ABLATION.PRG  (39+ ISAs · SESSION 104)</text>')
    body.append(f'  <text x="452" y="177" fill="{INK_SEC}" font-family=\'{SANS}\' font-size="11.5">Pure-stdlib multi-ISA RE + 6-layer cyber-physical analyzers,</text>')
    body.append(f'  <text x="452" y="194" fill="{INK_SEC}" font-family=\'{SANS}\' font-size="11.5">KEVLAR MCP CDR firewall, C11 CEROTTO DFIR &amp; CNSA 2.0 CBOM.</text>')

    a_stats = [("39+ ISAs", "646/646 tests"), ("1 -> 384", "MIPS-IV N32"), ("1 -> 107", "PA-RISC CFGs")]
    for idx, (v, n) in enumerate(a_stats):
        ax = 452 + idx * 124
        body.append(f'  <rect x="{ax}" y="206" width="116" height="44" fill="{INSET_BG}" stroke="{FRAME}" stroke-width="1"/>')
        body.append(f'  <text x="{ax + 9}" y="225" fill="{ACCENT_2}" font-family=\'{MONO}\' font-size="13.2" font-weight="700">{v}</text>')
        body.append(f'  <text x="{ax + 9}" y="241" fill="{INK_MUTED}" font-family=\'{SANS}\' font-size="10.0">{n}</text>')
    body.append(f'  <text x="452" y="274" fill="{INK_MUTED}" font-family=\'{MONO}\' font-size="9.4" font-weight="700">REPOS: ablation · nuclide-workbench · kevlar · cerotto</text>')
    body.append(f'  <text x="452" y="289" fill="{EMERALD_INK}" font-family=\'{MONO}\' font-size="9.1" font-weight="700">S104: m88k M88kDecoder 0-&gt;192 | ldap_init 3.64x | 85 tests</text>')

    body.append(f'  <text x="32" y="318" fill="{INK_MUTED}" font-family=\'{MONO}\' font-size="10.0" font-weight="700">CONSTITUTIONAL: advisory_only=True | clinical_action_authorized=False | sentience_claimed=False | zero_target_exec=True</text>')

    return _gem_window_shell(
        "suites",
        880,
        348,
        "03 - Zoe Local AI Workstation and ABLATION v3.0 Security Suite",
        "D:\\ZOE_AND_ABLATION_S104.APP",
        "Session 104 Tool Gaps Closed (commit eac96b82) | zoe-doc-audit 100.00%",
        "100% PUBLIC ON GITHUB",
        "\n".join(body),
        thumb_y_ratio=0.52,
    )


def build_open_research_card() -> str:
    body = []
    body.append(_badge(32, 74, 248, 20, "04 · PAPERS, INSTRUMENTS &amp; CAD"))
    body.append(_badge(612, 74, 220, 20, "LATEX / GTK3 / OPENSCAD / PPTX", bg=BADGE_BG, ink=BADGE_INK, border=ACCENT))

    body.append(f'  <text x="32" y="121" fill="{INK}" font-family=\'{SANS}\' font-size="22" font-weight="800">39 Monographs, SafeConvert, Fieldglass, GEM SDK &amp; Maison Zoe</text>')
    body.append(f'  <text x="32" y="142" fill="{INK_SEC}" font-family=\'{SANS}\' font-size="12.8">Open LaTeX manuscripts (#01-#39), zero-internet humanitarian safety app, optical tomography, GTK/Cairo GEM SDK, and open CAD.</text>')

    cards = [
        ("39 Papers", "Open LaTeX Archive", "NISTIR 8367 · #26 91.26%", ACCENT),
        ("SafeConvert", "$0.00 Safety Utility", "0-network PWA/APK/Swift6", EMERALD_INK),
        ("Fieldglass", "+ GEM GTK/Cairo SDK", "65/65 gem_stress · Optics", ACCENT_2),
        ("Maison Zoe", "Assistive Open CAD", "109/109 STL/DXF verified", ACCENT),
    ]
    cw, gap = 191, 12
    for idx, (val, lbl, note, col) in enumerate(cards):
        cx = 32 + idx * (cw + gap)
        cy = 158
        body.append(_card_box(cx, cy, cw, 74, fill=CARD_BG, border=FRAME, shadow=True))
        body.append(f'  <text x="{cx + 12}" y="{cy + 27}" fill="{col}" font-family=\'{MONO}\' font-size="17.5" font-weight="700">{val}</text>')
        body.append(f'  <text x="{cx + 12}" y="{cy + 46}" fill="{INK}" font-family=\'{MONO}\' font-size="10.2" font-weight="700">{lbl}</text>')
        body.append(f'  <text x="{cx + 12}" y="{cy + 62}" fill="{INK_MUTED}" font-family=\'{SANS}\' font-size="10.2">{note}</text>')

    body.append(f'  <text x="32" y="256" fill="{INK_MUTED}" font-family=\'{MONO}\' font-size="10.0" font-weight="700">PROOF DECKS (PPTX): Session 104 Tool Gaps (10s) · Session 103 Multi-ISA (8s) · 8-Book Inverse Spine (10s)</text>')

    return _gem_window_shell(
        "papers",
        880,
        286,
        "04 - 39 Research Monographs, SafeConvert, Fieldglass, GEM SDK, and Maison Zoe Open Hardware",
        "F:\\PAPERS_INSTRUMENTS_CAD.DIR",
        "39 Open Monographs (#01-#39) | 5 Assistive CAD Kits | Executive PPTX Decks",
        "OPEN SOURCE · ZERO PAYWALLS",
        "\n".join(body),
        thumb_y_ratio=0.70,
    )


def build_disclosures_card() -> str:
    body = []
    # Left Pane: Coordinated Disclosures
    body.append(_card_box(32, 74, 412, 210, fill=CARD_BG, border=FRAME, shadow=True))
    body.append(f'  <rect x="33" y="75" width="410" height="22" fill="{CARD_ALT}"/>')
    body.append(f'  <line x1="32" y1="97" x2="444" y2="97" stroke="{FRAME}" stroke-width="1"/>')
    body.append(f'  <text x="44" y="90" fill="{CRIT_INK}" font-family=\'{MONO}\' font-size="10.5" font-weight="700">COORDINATED VULNERABILITY DISCLOSURES (6 CVEs + 4)</text>')

    cves = [
        ("CVE-2026-76420", "Cisco FMC Peer Impersonation", "9.0 CRIT", CRIT_BG, CRIT_INK, CRIT_BORDER),
        ("CVE-2025-4364", "CISA ICS (ICSA-25-140-11)", "8.7 HIGH", AMBER_BG, AMBER_INK, AMBER_BORDER),
        ("CVE-2026-76412", "Cisco FMC Root Priv-Esc", "8.5 HIGH", AMBER_BG, AMBER_INK, AMBER_BORDER),
        ("CVE-2026-76413", "Cisco FMC SSO Token Forgery", "8.5 HIGH", AMBER_BG, AMBER_INK, AMBER_BORDER),
        ("CVE-2026-76447", "Cisco ISE OCSP Auth Bypass", "5.3 MED", BADGE_BG, BADGE_INK, ACCENT),
        ("CVE-2026-20241", "Cisco ISE (+4 Hardening Credits)", "5.3 MED", BADGE_BG, BADGE_INK, ACCENT),
    ]
    for idx, (cid, desc, sev, sbg, sink, sbdr) in enumerate(cves):
        ry = 114 + idx * 28
        if idx > 0:
            body.append(f'  <line x1="42" y1="{ry - 14}" x2="434" y2="{ry - 14}" stroke="{INSET_BG}" stroke-width="1"/>')
        body.append(f'  <text x="44" y="{ry + 2}" fill="{INK}" font-family=\'{MONO}\' font-size="10.8" font-weight="700">{cid}</text>')
        body.append(f'  <text x="158" y="{ry + 2}" fill="{INK_SEC}" font-family=\'{SANS}\' font-size="10.8">{desc}</text>')
        body.append(_badge(370, ry - 11, 64, 17, sev, bg=sbg, ink=sink, border=sbdr))

    # Right Pane: 34 Public GitHub Fleet & 5 Social Channels
    body.append(_card_box(458, 74, 374, 210, fill=CARD_BG, border=FRAME, shadow=True))
    body.append(f'  <rect x="459" y="75" width="372" height="22" fill="{CARD_ALT}"/>')
    body.append(f'  <line x1="458" y1="97" x2="832" y2="97" stroke="{FRAME}" stroke-width="1"/>')
    body.append(f'  <text x="470" y="90" fill="{ACCENT}" font-family=\'{MONO}\' font-size="10.5" font-weight="700">PUBLIC GITHUB FLEET (34 REPOS · 16 ACTIVE)</text>')

    fleet = [
        ("AI &amp; Spine (4)", "Zoe, metacog-gate, zoe-aza, frontier-os", ACCENT),
        ("Security (5)", "ablation, workbench, kevlar, cerotto, cbom", ACCENT_2),
        ("Research (3)", "research-papers, fieldglass, GEM SDK", ACCENT),
        ("Safety/CAD (4)", "SafeConvert, maison-zoe, portal &amp; hub", EMERALD_INK),
    ]
    for idx, (cat, repos, col) in enumerate(fleet):
        fy = 106 + idx * 34
        body.append(f'  <rect x="468" y="{fy}" width="354" height="28" fill="{INSET_BG}" stroke="{FRAME}" stroke-width="1"/>')
        body.append(f'  <text x="478" y="{fy + 18}" fill="{col}" font-family=\'{MONO}\' font-size="10.4" font-weight="700">{cat}</text>')
        body.append(f'  <text x="582" y="{fy + 18}" fill="{INK_SEC}" font-family=\'{SANS}\' font-size="10.8">{repos}</text>')

    body.append(f'  <rect x="468" y="246" width="354" height="28" fill="{TITLE_BG}" stroke="{FRAME}" stroke-width="1"/>')
    body.append(f'  <text x="645" y="264" text-anchor="middle" fill="{TITLE_INK}" font-family=\'{MONO}\' font-size="9.6" font-weight="700">+ 18 Archives · 515 AI/LLM · nuclide-research.com</text>')

    return _gem_window_shell(
        "disclosures",
        880,
        308,
        "05 - Coordinated Vulnerability Disclosures and 34 Public GitHub Repositories",
        "A:\\CVES_AND_34_REPOS.DOC",
        "6 Assigned CVEs (CVSS 9.0 Crit + CISA ICS) | 4 Cisco Hardening Credits",
        "X · MEDIUM · IG · TIKTOK · GH",
        "\n".join(body),
        thumb_y_ratio=0.85,
    )


def main() -> int:
    cards = {
        "hero-card.svg": build_hero_card(),
        "inverse-spine-card.svg": build_inverse_spine_card(),
        "metacog-card.svg": build_metacog_card(),
        "zoe-ablation-card.svg": build_zoe_ablation_card(),
        "open-research-hardware-card.svg": build_open_research_card(),
        "disclosures-card.svg": build_disclosures_card(),
    }
    ASSETS.mkdir(parents=True, exist_ok=True)
    for name, content in cards.items():
        assert "\u2014" not in content, f"U+2014 em dash found in {name}"
        ET.fromstring(content)  # strict XML validation
        out = ASSETS / name
        out.write_text(content, encoding="utf-8")
        print(f"Wrote {out} ({len(content.encode('utf-8')):,} bytes) [XML OK]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
