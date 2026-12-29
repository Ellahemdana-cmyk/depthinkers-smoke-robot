"""Génération du schéma d'architecture logicielle/IA et de la figure EDA datasets.

Produit dans `docs/figures/` :
- `architecture_logicielle_ia.png`
- `dataset_analysis.png`
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
FIGURES_DIR = ROOT / "docs" / "figures"


def draw_box(
    ax,
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    subtitle: str,
    face: str,
    edge: str,
    title_color: str = "#0F172A",
    sub_color: str = "#334155",
) -> tuple[float, float, float, float]:
    """Dessine un bloc arrondi propre avec titre et sous-texte centrés."""
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.012,rounding_size=0.02",
        facecolor=face,
        edgecolor=edge,
        linewidth=2.0,
    )
    ax.add_patch(patch)
    cx = x + w / 2.0
    if subtitle:
        ax.text(cx, y + h * 0.67, title, ha="center", va="center", fontsize=10.5, fontweight="bold", color=title_color)
        ax.text(cx, y + h * 0.30, subtitle, ha="center", va="center", fontsize=8.4, color=sub_color, linespacing=1.28)
    else:
        ax.text(cx, y + h * 0.5, title, ha="center", va="center", fontsize=10.5, fontweight="bold", color=title_color)
    return (x, y, w, h)


def draw_arrow(
    ax,
    start: tuple[float, float],
    end: tuple[float, float],
    label: str = "",
    color: str = "#334155",
    rad: float = 0.0,
    lx_off: float = 0.0,
    ly_off: float = 0.02,
    lw: float = 1.9,
) -> None:
    """Trace une flèche nette et sa légende éventuelle."""
    arrow = FancyArrowPatch(
        start,
        end,
        arrowstyle="-|>,head_length=7,head_width=4.5",
        connectionstyle=f"arc3,rad={rad}",
        color=color,
        linewidth=lw,
    )
    ax.add_patch(arrow)
    if label:
        mx = 0.5 * (start[0] + end[0]) + lx_off
        my = 0.5 * (start[1] + end[1]) + ly_off
        ax.text(
            mx,
            my,
            label,
            ha="center",
            va="center",
            fontsize=8.0,
            fontweight="bold",
            color=color,
            bbox=dict(boxstyle="round,pad=0.18", facecolor="#FFFFFF", edgecolor="none", alpha=0.88),
        )


def build_software_diagram(out_path: Path) -> None:
    """Schéma bloc logiciel & place des deux modèles d'IA."""
    fig, ax = plt.subplots(figsize=(14.5, 8.2), dpi=200)
    fig.patch.set_facecolor("#F8FAFC")
    ax.set_facecolor("#F8FAFC")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(
        0.5,
        0.955,
        "Architecture Logicielle & Pipeline Double IA — Groupe Depthinkers",
        ha="center",
        va="center",
        fontsize=15,
        fontweight="bold",
        color="#0F172A",
    )
    ax.text(
        0.5,
        0.920,
        "Fusion Perception Visuelle (YOLOv8n) + Capteurs Simulés (Pygame 2D) -> Arbre de Décision & Safety Override",
        ha="center",
        va="center",
        fontsize=10.5,
        color="#475569",
    )

    # Branche Haute : Pipeline Vision YOLOv8n
    ax.text(0.04, 0.84, "BRANCHE 1 — VISION PAR ORDINATEUR (YOLOv8n)", fontsize=10, fontweight="bold", color="#1D4ED8")
    draw_box(
        ax, 0.04, 0.63, 0.17, 0.17,
        "1. Acquisition Vidéo",
        "Flux caméra 640×480\nRedimensionnement\net normalisation RGB",
        face="#E0F2FE", edge="#0284C7"
    )
    draw_box(
        ax, 0.25, 0.63, 0.21, 0.17,
        "2. IA #1 : YOLOv8n",
        "Détection 2 classes (smoke, fire)\nPoids D-Fire (NCNN / ONNX)\nSeuils : S >= 0.30 | F >= 0.35",
        face="#FFEDD5", edge="#EA580C", title_color="#9A3412"
    )
    draw_box(
        ax, 0.50, 0.63, 0.18, 0.17,
        "3. Lissage Temporel",
        "Fenêtre glissante 10 frames\nAlerte confirmée si >= 5/10\n(coupe faux positifs isolés)",
        face="#FEF3C7", edge="#D97706"
    )

    # Branche Basse : Pipeline Capteurs Physiques
    ax.text(0.04, 0.45, "BRANCHE 2 — CAPTEURS SIMULÉS DANS PYGAME 2D", fontsize=10, fontweight="bold", color="#15803D")
    draw_box(
        ax, 0.04, 0.24, 0.17, 0.17,
        "1. Lecture Capteurs",
        "• 3× HC-SR04 (cm)\n• MQ-2 A0 (0..100 %)\n• Flamme IR (D2) + DHT22",
        face="#DCFCE7", edge="#15803D"
    )
    draw_box(
        ax, 0.25, 0.24, 0.21, 0.17,
        "2. Filtrage & Latch",
        "Moyenne glissante MQ-2 (5 éch.)\nMémorisation impulsion flamme\n3.5 s (anti-faux négatifs)",
        face="#DCFCE7", edge="#15803D"
    )
    draw_box(
        ax, 0.50, 0.24, 0.18, 0.17,
        "3. Fusion Vecteur d'État",
        "Vecteur 9 variables :\n[d_Av, d_G, d_D, MQ2, IR,\nTemp, Y_smoke, Y_fire, ox]",
        face="#DBEAFE", edge="#1D4ED8"
    )

    # Colonne Droite : Décision & Action
    draw_box(
        ax, 0.73, 0.56, 0.23, 0.23,
        "IA #2 : Arbre de Décision",
        "DecisionTreeClassifier (depth=8)\n~200 µs/décision | 14 Ko\n6 classes : PATROL, TURN_L/R,\nAPPROACH, STOP_ALERT, RETREAT",
        face="#DCFCE7", edge="#16A34A", title_color="#14532D"
    )
    draw_box(
        ax, 0.73, 0.34, 0.23, 0.16,
        "Couche SafetyOverride",
        "Règles déterministes prioritaires :\nFlamme IR < 85 cm ou T >= 55 °C\n-> Force RETREAT_SAFE immédiat",
        face="#FEE2E2", edge="#DC2626", title_color="#991B1B"
    )
    draw_box(
        ax, 0.73, 0.10, 0.23, 0.18,
        "Actions & Tableau de Bord 2D",
        "• Commandes de déplacement 2D\n• Alarme visuelle & télémétrie\n• Captures PNG + Logs JSON",
        face="#F1F5F9", edge="#334155"
    )

    # Bandeau bas : Simulation & MLOps
    draw_box(
        ax, 0.04, 0.06, 0.64, 0.11,
        "Application Simulateur 2D Pygame (robot_sim.py)",
        "Exécute les MÊMES modèles YOLOv8n + Arbre de Décision en boucle fermée\n"
        "Scénarios S1-S3, Upload Photo (U), Caméra Live (L) et pilotage manuel (8/2/4/6)",
        face="#EDE9FE", edge="#6D28D9", title_color="#4C1D95"
    )

    # Flèches Vision
    draw_arrow(ax, (0.21, 0.715), (0.25, 0.715), "", color="#0284C7")
    draw_arrow(ax, (0.46, 0.715), (0.50, 0.715), "Boîtes +\nConfiances", color="#EA580C", ly_off=0.035)
    draw_arrow(ax, (0.59, 0.63), (0.59, 0.41), "yolo_smoke,\nyolo_fire, ox", color="#D97706", lx_off=-0.065, ly_off=0.0)

    # Flèches Capteurs
    draw_arrow(ax, (0.21, 0.325), (0.25, 0.325), "", color="#15803D")
    draw_arrow(ax, (0.46, 0.325), (0.50, 0.325), "Capteurs\nsimulés", color="#15803D", ly_off=0.03)

    # Flèches Fusion -> Arbre -> Safety -> Actionneurs
    draw_arrow(ax, (0.68, 0.34), (0.73, 0.64), "9 features", color="#1D4ED8", rad=-0.10, lx_off=0.022, ly_off=0.075)
    draw_arrow(ax, (0.845, 0.56), (0.845, 0.50), "Action prédite", color="#16A34A", lx_off=0.065, ly_off=0.0)
    draw_arrow(ax, (0.845, 0.34), (0.845, 0.28), "Commande sûre", color="#DC2626", lx_off=0.065, ly_off=0.0)

    plt.tight_layout()
    fig.savefig(out_path, dpi=200)
    plt.close(fig)


def build_dataset_analysis_figure(out_path: Path) -> None:
    """Génère la figure d'analyse exploratoire des deux datasets (D-Fire & Capteurs+Vision)."""
    fig, (ax1, ax2) = plt.subplots(
        1,
        2,
        figsize=(14.6, 4.9),
        dpi=200,
        gridspec_kw={"width_ratios": [1.02, 1.18], "wspace": 0.30},
    )
    fig.patch.set_facecolor("#F8FAFC")

    # --- Panneau gauche : D-Fire Splits & Déséquilibre ---
    ax1.set_facecolor("#FFFFFF")
    splits = ["Train\n(14 122 img)", "Val\n(3 099 img)", "Test\n(4 306 img)"]
    bg_counts = [6458, 1375, 2005]
    smoke_counts = [6894, 1550, 2081]
    fire_counts = [3828, 879, 1115]

    x = np.arange(len(splits))
    w = 0.25
    b1 = ax1.bar(x - w, bg_counts, width=w, label="Background / Sain (45,7 %)", color="#64748B", edgecolor="#334155", linewidth=0.6)
    b2 = ax1.bar(x, smoke_counts, width=w, label="Images Smoke (11 865 boîtes)", color="#0284C7", edgecolor="#0369A1", linewidth=0.6)
    b3 = ax1.bar(x + w, fire_counts, width=w, label="Images Fire (14 692 boîtes)", color="#EA580C", edgecolor="#C2410C", linewidth=0.6)

    for bars in (b1, b2, b3):
        for bar in bars:
            h = bar.get_height()
            ax1.text(
                bar.get_x() + bar.get_width() / 2.0,
                h + 120,
                f"{int(h):,}".replace(",", " "),
                ha="center",
                va="bottom",
                fontsize=8.0,
                fontweight="bold",
                color="#1E293B",
            )

    ax1.set_xticks(x)
    ax1.set_xticklabels(splits, fontsize=9.5, fontweight="bold", color="#0F172A")
    ax1.set_ylabel("Nombre d'images", fontsize=9.5, fontweight="bold", color="#334155")
    ax1.set_ylim(0, 8200)
    ax1.grid(axis="y", linestyle="--", alpha=0.35, color="#94A3B8")
    ax1.set_axisbelow(True)
    for spine in ("top", "right"):
        ax1.spines[spine].set_visible(False)

    ax1.set_title(
        "Dataset Vision D-Fire : 21 527 images (0 label manquant)",
        fontsize=11.0,
        fontweight="bold",
        color="#0F172A",
        pad=10,
    )
    ax1.legend(loc="upper right", fontsize=8.3, frameon=True, facecolor="#F8FAFC", edgecolor="#CBD5E1")
    ax1.text(
        0.97,
        0.64,
        "Constats EDA :\n• 45,7 % négatifs (anti-FP)\n• Fire sous-représenté (27,1 % train)\n  → oversampling +1 914 petits feux\n• Sanitisation boîtes [0, 1]",
        transform=ax1.transAxes,
        ha="right",
        va="top",
        fontsize=8.0,
        color="#0F172A",
        bbox=dict(boxstyle="round,pad=0.45", facecolor="#FEF3C7", edgecolor="#D97706", linewidth=1.0),
    )

    # --- Panneau droit : Profil moyen du dataset Capteurs+Vision ---
    csv_path = ROOT / "data" / "robot_movement_dataset.csv"
    df = pd.read_csv(csv_path)
    actions_order = [
        "PATROL_FORWARD",
        "TURN_LEFT",
        "TURN_RIGHT",
        "APPROACH_SMOKE",
        "STOP_ALERT",
        "RETREAT_SAFE",
    ]
    cols_meta = [
        ("dist_front_cm", "Dist. Av\n(cm)", lambda v: f"{v:.0f}"),
        ("mq2_smoke_pct", "MQ-2\n(%)", lambda v: f"{v:.1f}"),
        ("temp_c", "Temp\n(°C)", lambda v: f"{v:.1f}"),
        ("flame_ir", "Flamme\nIR (%)", lambda v: f"{v * 100:.0f}"),
        ("yolo_smoke_conf", "YOLO\nSmoke", lambda v: f"{v:.2f}"),
        ("yolo_fire_conf", "YOLO\nFire", lambda v: f"{v:.2f}"),
    ]

    grouped = df.groupby("action")[ [c[0] for c in cols_meta] ].mean().reindex(actions_order)
    raw_mat = grouped.to_numpy(dtype=float)
    col_min = raw_mat.min(axis=0, keepdims=True)
    col_ptp = np.maximum(np.ptp(raw_mat, axis=0, keepdims=True), 1e-9)
    norm_mat = (raw_mat - col_min) / col_ptp

    ax2.imshow(norm_mat, cmap="YlOrRd", aspect="auto", vmin=0.0, vmax=1.0)
    ax2.set_xticks(np.arange(len(cols_meta)))
    ax2.set_xticklabels([c[1] for c in cols_meta], fontsize=8.8, fontweight="bold", color="#0F172A")
    ax2.set_yticks(np.arange(len(actions_order)))
    ax2.set_yticklabels([f"{a} (1k)" for a in actions_order], fontsize=8.3, fontweight="bold", color="#0F172A")

    for r_i in range(len(actions_order)):
        for c_j, (_, _, fmt) in enumerate(cols_meta):
            val_txt = fmt(raw_mat[r_i, c_j])
            txt_col = "#FFFFFF" if norm_mat[r_i, c_j] > 0.60 else "#0F172A"
            ax2.text(
                c_j,
                r_i,
                val_txt,
                ha="center",
                va="center",
                fontsize=8.6,
                fontweight="bold",
                color=txt_col,
            )

    ax2.set_xticks(np.arange(-0.5, len(cols_meta), 1), minor=True)
    ax2.set_yticks(np.arange(-0.5, len(actions_order), 1), minor=True)
    ax2.grid(which="minor", color="#FFFFFF", linestyle="-", linewidth=1.4)
    ax2.tick_params(which="minor", bottom=False, left=False)
    ax2.set_title(
        "Dataset Capteurs+Vision : 6 000 éch. équilibrés (0 NaN, moy./classe)",
        fontsize=11.0,
        fontweight="bold",
        color="#0F172A",
        pad=10,
    )

    fig.subplots_adjust(left=0.06, right=0.985, top=0.88, bottom=0.14, wspace=0.34)
    fig.savefig(out_path, dpi=200)
    plt.close(fig)


def main() -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    sw_out = FIGURES_DIR / "architecture_logicielle_ia.png"
    ds_out = FIGURES_DIR / "dataset_analysis.png"
    build_software_diagram(sw_out)
    build_dataset_analysis_figure(ds_out)
    print(f"Schémas générés :\n  - {sw_out}\n  - {ds_out}")


if __name__ == "__main__":
    main()
