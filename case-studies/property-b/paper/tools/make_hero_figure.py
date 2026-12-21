#!/usr/bin/env python3
"""Generate the MathRSI Page-1 vector hero overview figure for Property B.

Produces:
  ../figures/fig1_hero_overview.pdf  (embedded vector PDF, pdf.fonttype=42)
  fig1_hero_overview.png             (240 dpi preview for visual inspection)

Every number is drawn strictly from the paper's proved results and audited scopes.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

# MathRSI Official Brand Palette
NAVY = "#0A2240"
TEAL = "#007672"
CRIMSON = "#B4232D"
AMBER = "#CC740C"
SLATE = "#526070"
CARD_BG = "#F2F6FB"
TEAL_BG = "#E8F4F3"
CRIMSON_BG = "#FDEAED"
AMBER_BG = "#FDF3E7"
BORDER = "#C6D0DC"
DIVIDER = "#DCE4EE"
MUTED = "#6B7A8C"
WHITE = "#FFFFFF"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "mathtext.fontset": "dejavusans",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "svg.fonttype": "none",
    "axes.unicode_minus": False,
})


def rounded_box(ax, x, y, w, h, *, fc=WHITE, ec=BORDER, lw=0.9, r=0.015, z=1):
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        transform=ax.transAxes,
        clip_on=False,
        zorder=z,
    )
    ax.add_patch(patch)
    return patch


def pill(ax, x, y, w, h, text, *, fc, ec, tc, fontsize=7.8, weight="bold", z=4):
    rounded_box(ax, x, y, w, h, fc=fc, ec=ec, lw=0.7, r=h / 2.0, z=z)
    ax.text(
        x + w / 2.0,
        y + h / 2.0,
        text,
        ha="center",
        va="center",
        fontsize=fontsize,
        fontweight=weight,
        color=tc,
        transform=ax.transAxes,
        zorder=z + 1,
    )


def main() -> None:
    fig = plt.figure(figsize=(11.2, 5.25), facecolor=WHITE)
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.axis("off")

    # Outer subtle frame matching MathRSI hero card grammar
    rounded_box(ax, 0.005, 0.009, 0.990, 0.982, fc=WHITE, ec=BORDER, lw=0.95, r=0.014, z=0)

    # ── Top KPI Header Banner ─────────────────────────────────────────────────
    rounded_box(ax, 0.016, 0.848, 0.968, 0.126, fc=CARD_BG, ec=DIVIDER, lw=0.85, r=0.012, z=1)
    ax.text(
        0.030,
        0.928,
        "Property B  ·  Improved Lower Bounds on $m(k)$",
        ha="left",
        va="center",
        fontsize=12.6,
        fontweight="bold",
        color=NAVY,
        transform=ax.transAxes,
        zorder=3,
    )
    ax.text(
        0.030,
        0.878,
        "Same-hypergraph incidence constraints across finite ($5 \\leq k \\leq 12$) and infinite ($k \\geq 12$) regimes",
        ha="left",
        va="center",
        fontsize=7.15,
        color=SLATE,
        transform=ax.transAxes,
        zorder=3,
    )

    # Four concise, uninflated pill badges on right of banner
    pill_specs = [
        (0.470, 0.144, "8 Pointwise (k = 5–12)", CRIMSON_BG, "#E6B6BC", CRIMSON),
        (0.621, 0.128, "Uniform (All k ≥ 12)", TEAL_BG, "#9AD0CD", TEAL),
        (0.756, 0.116, "Lean 4 (Uniform)", "#E5ECF6", "#B3C4DB", NAVY),
        (0.879, 0.094, "Exact Certs", AMBER_BG, "#E8C59B", AMBER),
    ]
    for px, pw, label, fc, ec, tc in pill_specs:
        pill(ax, px, 0.884, pw, 0.055, label, fc=fc, ec=ec, tc=tc, fontsize=7.6)

    # ── Panel (a): Left — Eight Improved Pointwise Lower Bounds ───────────────
    pa_x, pa_y, pa_w, pa_h = 0.016, 0.025, 0.486, 0.803
    rounded_box(ax, pa_x, pa_y, pa_w, pa_h, fc=WHITE, ec=DIVIDER, lw=0.85, r=0.012, z=1)

    ax.text(
        pa_x + 0.020,
        pa_y + pa_h - 0.044,
        "(a) Eight Improved Pointwise Lower Bounds (5 ≤ k ≤ 12)",
        ha="left",
        va="center",
        fontsize=10.3,
        fontweight="bold",
        color=NAVY,
        transform=ax.transAxes,
        zorder=3,
    )
    ax.text(
        pa_x + 0.020,
        pa_y + pa_h - 0.082,
        "Edge gain $L_k - L_{\\mathrm{ref}}(k)$ over the specified reference bound (linear scale)",
        ha="left",
        va="center",
        fontsize=7.85,
        color=SLATE,
        transform=ax.transAxes,
        zorder=3,
    )

    # Embedded matplotlib axis for bars in Panel (a)
    bar_ax = fig.add_axes([0.078, 0.138, 0.408, 0.562])
    bar_ax.set_facecolor(WHITE)

    rows = [
        (5, 32, 35, 3, "gl"),
        (6, 64, 67, 3, "gl"),
        (7, 128, 131, 3, "gl"),
        (8, 263, 267, 4, "gl"),
        (9, 538, 543, 5, "gl"),
        (10, 1085, 1112, 27, "rs"),
        (11, 2245, 2275, 30, "rs"),
        (12, 4633, 4664, 31, "rs_top"),
    ]
    ys = [7.60, 6.68, 5.76, 4.84, 3.92, 2.02, 1.10, 0.18]

    for (k, ref, new, gain, grp), y in zip(rows, ys):
        if grp == "gl":
            color = TEAL
            alpha = 0.88
            gain_color = TEAL
        elif grp == "rs":
            color = NAVY
            alpha = 0.90
            gain_color = NAVY
        else:
            color = CRIMSON
            alpha = 0.88
            gain_color = CRIMSON

        bar_ax.barh(y, gain, height=0.62, color=color, alpha=alpha, edgecolor="none", zorder=3)
        bar_ax.text(
            -1.0,
            y,
            f"$k={k}$",
            ha="right",
            va="center",
            fontsize=8.9,
            fontweight="bold",
            color=NAVY,
        )
        label_x = gain + 0.95
        ref_str = f"{ref:,}"
        new_str = f"{new:,}"
        bar_ax.text(
            label_x,
            y,
            f"{ref_str} → {new_str}",
            ha="left",
            va="center",
            fontsize=8.1,
            color=SLATE,
        )
        if k < 8:
            g_off = 8.4
        elif k < 10:
            g_off = 10.1
        else:
            g_off = 13.7
        bar_ax.text(
            label_x + g_off,
            y,
            f"(+{gain})",
            ha="left",
            va="center",
            fontsize=8.4,
            fontweight="bold",
            color=gain_color,
        )

    # Dashed divider indicating reference-source boundary between k=9 and k=10
    div_y = 2.98
    bar_ax.axhline(div_y, color=BORDER, linestyle="--", linewidth=1.0, zorder=2)
    bar_ax.text(
        53.2,
        div_y + 0.22,
        "Ref: Grill–Linzmayer [Thm. 1]",
        ha="right",
        va="bottom",
        fontsize=7.45,
        style="italic",
        color=TEAL,
    )
    bar_ax.text(
        53.2,
        div_y - 0.16,
        "Ref: Certified $B_{\\mathrm{RS}}(k)+1$",
        ha="right",
        va="top",
        fontsize=7.45,
        style="italic",
        color=NAVY,
    )

    bar_ax.set_xlim(0, 54.0)
    bar_ax.set_ylim(-0.44, 8.20)
    bar_ax.set_xticks([0, 10, 20, 30])
    bar_ax.set_xticklabels(["0", "+10", "+20", "+30"], fontsize=8.0, color=SLATE)
    bar_ax.set_yticks([])
    bar_ax.grid(axis="x", color=DIVIDER, linewidth=0.65, zorder=0)
    bar_ax.set_axisbelow(True)
    for spine in ("top", "right"):
        bar_ax.spines[spine].set_visible(False)
    bar_ax.spines["left"].set_color(BORDER)
    bar_ax.spines["bottom"].set_color(BORDER)
    bar_ax.spines["left"].set_linewidth(0.85)
    bar_ax.spines["bottom"].set_linewidth(0.85)
    bar_ax.tick_params(axis="x", length=3.5, color=BORDER, pad=3)

    ax.text(
        pa_x + pa_w / 2.0,
        pa_y + 0.059,
        "Edge gain over stated reference (computer-assisted certificates)",
        ha="center",
        va="center",
        fontsize=7.75,
        color=SLATE,
        transform=ax.transAxes,
    )
    # Subtle micro-legend strip inside Panel (a)
    ax.add_patch(Rectangle((pa_x + 0.036, pa_y + 0.022), 0.011, 0.015,
                           facecolor=TEAL, edgecolor="none", transform=ax.transAxes, zorder=3))
    ax.text(pa_x + 0.052, pa_y + 0.029, "vs. Grill–Linzmayer [Thm. 1]",
            ha="left", va="center", fontsize=7.0, color=MUTED, transform=ax.transAxes)
    ax.add_patch(Rectangle((pa_x + 0.246, pa_y + 0.022), 0.011, 0.015,
                           facecolor=NAVY, edgecolor="none", transform=ax.transAxes, zorder=3))
    ax.add_patch(Rectangle((pa_x + 0.260, pa_y + 0.022), 0.011, 0.015,
                           facecolor=CRIMSON, edgecolor="none", transform=ax.transAxes, zorder=3))
    ax.text(pa_x + 0.276, pa_y + 0.029, "vs. Certified $B_{\\mathrm{RS}}(k)+1$ (peak crimson)",
            ha="left", va="center", fontsize=7.0, color=MUTED, transform=ax.transAxes)

    # ── Panel (b): Right — Uniform Theorem & Verification Scope ──────────────
    pb_x, pb_y, pb_w, pb_h = 0.518, 0.025, 0.466, 0.803
    rounded_box(ax, pb_x, pb_y, pb_w, pb_h, fc=WHITE, ec=DIVIDER, lw=0.85, r=0.012, z=1)

    ax.text(
        pb_x + 0.020,
        pb_y + pb_h - 0.044,
        "(b) Uniform Growing Gain & Verification Scope",
        ha="left",
        va="center",
        fontsize=10.3,
        fontweight="bold",
        color=NAVY,
        transform=ax.transAxes,
        zorder=3,
    )
    ax.text(
        pb_x + 0.020,
        pb_y + pb_h - 0.082,
        "Exact infinite-range theorem, structural principle, and audited boundaries",
        ha="left",
        va="center",
        fontsize=7.85,
        color=SLATE,
        transform=ax.transAxes,
        zorder=3,
    )

    def accent_card(y, h, accent, bg, title, badge_text, badge_bg, badge_ec, badge_tc):
        cx = pb_x + 0.019
        cw = pb_w - 0.038
        rounded_box(ax, cx, y, cw, h, fc=bg, ec=DIVIDER, lw=0.8, r=0.011, z=2)
        bar = Rectangle((cx, y + 0.008), 0.0068, h - 0.016, facecolor=accent, edgecolor="none",
                        transform=ax.transAxes, zorder=3)
        ax.add_patch(bar)
        ax.text(
            cx + 0.018,
            y + h - 0.033,
            title,
            ha="left",
            va="center",
            fontsize=8.95,
            fontweight="bold",
            color=NAVY,
            transform=ax.transAxes,
            zorder=4,
        )
        bw = 0.084 if len(badge_text) <= 8 else 0.106
        pill(ax, cx + cw - bw - 0.012, y + h - 0.050, bw, 0.035,
             badge_text, fc=badge_bg, ec=badge_ec, tc=badge_tc, fontsize=7.0, z=4)
        return cx + 0.018, cw - 0.030

    # Card 1: Uniform Theorem (Teal accent)
    c1_y, c1_h = 0.456, 0.252
    lx, _ = accent_card(
        c1_y, c1_h, TEAL, CARD_BG,
        "Uniform Theorem (Thm. 3.1)",
        "All k ≥ 12", TEAL_BG, "#9AD0CD", TEAL,
    )
    ax.text(
        pb_x + pb_w / 2.0,
        c1_y + 0.172,
        r"$m(k) \geq B_{\mathrm{RS}}(k) + \Delta(k) + 1$",
        ha="center",
        va="center",
        fontsize=11.5,
        color=NAVY,
        transform=ax.transAxes,
        zorder=4,
    )
    ax.text(
        pb_x + pb_w / 2.0,
        c1_y + 0.106,
        r"$\Delta(k) = \left\lfloor \dfrac{\sqrt{B_{\mathrm{RS}}(k)}}{8(1 + \log k)} \right\rfloor \geq \left\lfloor \dfrac{2^{k/2}}{8(1 + \log k)} \right\rfloor \geq 2$",
        ha="center",
        va="center",
        fontsize=8.35,
        color=TEAL,
        transform=ax.transAxes,
        zorder=4,
    )
    ax.text(
        pb_x + pb_w / 2.0,
        c1_y + 0.049,
        "Lean-implied floor:  $k=12\\!: \\geq 2$  ·  $k=17\\!: \\geq 11$  ·  $k=32\\!: \\geq 1{,}834$  ·  $k=64\\!: > 10^8$",
        ha="center",
        va="center",
        fontsize=6.9,
        color=NAVY,
        transform=ax.transAxes,
        zorder=4,
    )
    ax.text(
        lx,
        c1_y + 0.017,
        r"Exponential lower-order gain over the 5-bound envelope $B_{\mathrm{RS}}(k)+1$; preserves leading order.",
        ha="left",
        va="center",
        fontsize=6.55,
        color=SLATE,
        transform=ax.transAxes,
        zorder=4,
    )

    # Card 2: Shared Structural Principle (Navy accent)
    c2_y, c2_h = 0.258, 0.174
    lx2, _ = accent_card(
        c2_y, c2_h, NAVY, WHITE,
        "Same-Hypergraph Principle",
        "2 Routes", "#E5ECF6", "#B3C4DB", NAVY,
    )
    ax.text(
        lx2,
        c2_y + 0.095,
        "• Uniform ($k \\geq 12$): min-vertex pair coverage → clique cap & Turán",
        ha="left",
        va="center",
        fontsize=7.45,
        color=NAVY,
        transform=ax.transAxes,
        zorder=4,
    )
    ax.text(
        lx2 + 0.015,
        c2_y + 0.066,
        "deficit → same accepted RS parameter $p$ absorbs $\\Delta(k)$ extra edges.",
        ha="left",
        va="center",
        fontsize=7.30,
        color=SLATE,
        transform=ax.transAxes,
        zorder=4,
    )
    ax.text(
        lx2,
        c2_y + 0.032,
        "• Finite ($5 \\leq k \\leq 12$): conditioned locks + shared bad pairs across layouts.",
        ha="left",
        va="center",
        fontsize=7.45,
        color=NAVY,
        transform=ax.transAxes,
        zorder=4,
    )

    # Card 3: Verification Scope (Amber accent)
    c3_y, c3_h = 0.078, 0.156
    lx3, _ = accent_card(
        c3_y, c3_h, AMBER, AMBER_BG,
        "Verification Scope",
        "Audited", "#F7E4CA", "#E8C59B", AMBER,
    )
    ax.text(
        lx3,
        c3_y + 0.084,
        "• Uniform ($k \\geq 12$): Lean 4 end-to-end proof (3 standard axioms only).",
        ha="left",
        va="center",
        fontsize=7.35,
        color=NAVY,
        transform=ax.transAxes,
        zorder=4,
    )
    ax.text(
        lx3,
        c3_y + 0.053,
        "• Finite ($k = 5$–$9$): exact rational certs; $k = 6$–$9$ independently replayed.",
        ha="left",
        va="center",
        fontsize=7.25,
        color=SLATE,
        transform=ax.transAxes,
        zorder=4,
    )
    ax.text(
        lx3,
        c3_y + 0.023,
        "• Finite ($k = 10$–$12$): $2^{52}$-scaled replay + rational checks ($m(5)\\geq 34$ Lean; $35$ partial).",
        ha="left",
        va="center",
        fontsize=6.75,
        color=SLATE,
        transform=ax.transAxes,
        zorder=4,
    )

    # Footer note comfortably inside Panel (b)
    ax.text(
        pb_x + pb_w / 2.0,
        pb_y + 0.026,
        "Overlap at $k = 12$: finite certificate gives $4{,}664$; uniform theorem gives $4{,}635$.",
        ha="center",
        va="center",
        fontsize=7.35,
        color=MUTED,
        transform=ax.transAxes,
    )

    out_dir = Path(__file__).resolve().parent
    pdf_path = out_dir.parent / "figures" / "fig1_hero_overview.pdf"
    png_path = out_dir / "fig1_hero_overview.png"
    fig.savefig(pdf_path, format="pdf", facecolor=WHITE)
    fig.savefig(png_path, format="png", dpi=240, facecolor=WHITE)
    plt.close(fig)
    print(f"Wrote {pdf_path} and {png_path}")


if __name__ == "__main__":
    main()
