#!/usr/bin/env python3
"""Render the 4 December 2026 world-news poster (1024x1024 PNG).

Run once, locally, to produce entry.png, which main.py then copies.
News facts are from the verified 4 Dec 2026 summary (CoinDesk, The Block,
The Neuron, Bloomberg, Reuters). Nothing is fetched at build time.
"""

import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

W, H = 1024, 1024
PAPER = "#FBF7EF"
INK = "#141414"
NAVY = "#1E3A5F"
RED = "#B91C1C"
GREEN = "#166534"
GREY = "#5B5B5B"
LIGHT = "#EFE7D8"
RULE = "#141414"


def wrap(text, width):
    return "\n".join(textwrap.wrap(text, width=width))


def box(ax, x, y, w, h, face, edge=INK, lw=1.2):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=face,
                           edgecolor=edge, linewidth=lw, zorder=1))


def text(ax, x, y, s, size, color=INK, weight="normal", ha="left",
         va="top", family="DejaVu Sans"):
    ax.text(x, y, s, fontsize=size, color=color, fontweight=weight,
            ha=ha, va=va, family=family, zorder=3)


def main():
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")
    ax.add_patch(Rectangle((0, 0), W, H, facecolor=PAPER, edgecolor="none"))

    # ---- Masthead -------------------------------------------------------
    ax.add_patch(Rectangle((0, 898), W, 126, facecolor=NAVY, edgecolor="none"))
    text(ax, 512, 1006, "T H E   W O R L D   I N   O N E   D A Y",
         21, color="#F5EFE2", ha="center")
    text(ax, 512, 968, "FRIDAY, 4 DECEMBER 2026",
         46, color="white", weight="bold", ha="center")

    # ---- Lead story -----------------------------------------------------
    text(ax, 40, 884, "BITCOIN CRASHES", 52, weight="bold")
    text(ax, 40, 806, "BELOW $50,000", 52, color=RED, weight="bold")
    sub = wrap("Intraday low near $48,900 \u2014 the first time under "
               "$49,000 since February 2024. Down 7% in a day and "
               "nearly 18% in a week.", 62)
    text(ax, 40, 722, sub, 21, color=GREY)

    # ---- Stat strip -----------------------------------------------------
    stats = [
        ("\u22127%", "Bitcoin in\n24 hours"),
        ("$715.6M", "ETF outflow \u2014\nlargest since\n27 May"),
        (">$1B", "liquidated in\n24 hours"),
        ("4", "Fear & Greed\nindex \u2014 a\nrecord low"),
    ]
    x0, y0, bw, bh, gap = 40, 523, 226, 130, 12
    for i, (num, label) in enumerate(stats):
        x = x0 + i * (bw + gap)
        box(ax, x, y0, bw, bh, LIGHT)
        text(ax, x + 14, y0 + bh - 14, num, 30, weight="bold")
        text(ax, x + 14, y0 + bh - 62, label, 15, color=GREY)

    # ---- Markets chart (left column) ------------------------------------
    text(ax, 40, 506, "THE DAY IN MARKETS", 20, weight="bold")
    ax.plot([40, 490], [474, 474], color=RULE, lw=1.5)
    bars = [
        ("Zcash (ZEC)", 25, GREEN),
        ("Algorand (ALGO)", 14, GREEN),
        ("Starknet (STRK)", 8, GREEN),
        ("Bitcoin (BTC)", -7, RED),
    ]
    by = 452
    for name, val, color in bars:
        text(ax, 40, by, name, 18)
        text(ax, 490, by, f"{val:+d}%", 18, color=color, weight="bold",
             ha="right")
        ax.add_patch(Rectangle((40, by - 32), max(abs(val) * 8.5, 4), 10,
                               facecolor=color, edgecolor="none"))
        by -= 52
    note = wrap("Solana and XRP fell 6\u201310%; Ether dropped below "
                "$1,550.", 40)
    text(ax, 40, 238, note, 16, color=GREY)

    # ---- AI column (right column) ---------------------------------------
    text(ax, 540, 506, "ARTIFICIAL INTELLIGENCE", 20, weight="bold")
    ax.plot([540, 984], [474, 474], color=RULE, lw=1.5)
    ai = [
        "Alibaba open-sources Qwen4",
        "MiniMax M4: 2.74T parameters",
        "Google releases MedGemma 2",
        "DeepSeek tightens open releases",
        "Nvidia chief grilled in Senate",
        "Anthropic shares rise 8% on debut",
    ]
    ay = 452
    for item in ai:
        text(ax, 540, ay, "\u2022  " + item, 16)
        ay -= 34

    # ---- Also in the news -----------------------------------------------
    text(ax, 40, 182, "ALSO IN THE NEWS", 20, weight="bold")
    ax.plot([40, 984], [148, 148], color=RULE, lw=1.5)
    also = [
        "NSA and US agencies urge a faster move to post-quantum "
        "encryption; Bitcoin Core developers make post-quantum signatures "
        "their top priority.",
        "DoorDash discloses an AI-assisted data breach; US employers cut "
        "6,000 jobs in November; a wallet idle for 17 years moved 50 BTC.",
    ]
    ay = 132
    for item in also:
        text(ax, 40, ay, "\u2022  " + wrap(item, 78), 15)
        ay -= 20 * (wrap(item, 78).count("\n") + 1) + 6

    # ---- Footer ---------------------------------------------------------
    ax.plot([40, 984], [40, 40], color=GREY, lw=1)
    text(ax, 40, 28,
         "Sources: CoinDesk, The Block, The Neuron, Bloomberg, Reuters "
         "\u2014 4 Dec 2026. Not investment advice.",
         12, color=GREY)

    fig.savefig("entry.png", dpi=100)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
