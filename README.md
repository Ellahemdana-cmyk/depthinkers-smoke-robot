# Depthinkers — Simulation 2D Pygame de Détection de Fumée & Feu (`V1 → V2 Physics-Informed`)

> **ESPRIT — 4e Année Ingénierie IA (`G2 - 4IA4`) | Module : Robotique et IA | Encadrant : M. Bilel Charfi**

Application interactive **100 % simulation 2D Pygame** combinant **vision par ordinateur YOLOv8n**, **Arbre de Décision** (`scikit-learn`) et **5 modèles de lois physiques**, articulée en **deux phases de développement successives** :
1. **`v1/` (Prototype Baseline)** — Jeux de données capteurs simulés (`6 000 × 9`) & vision **D-Fire** (`21 527` images), modèle **YOLOv8n** (`best.pt` + exports légers `ONNX` / `NCNN`), Arbre de Décision V1 (`movement_tree.joblib`, `tree_rules.txt`, `46` feuilles), simulateur 2D Pygame V1 (`S1`–`S3`, Upload Photo, DroidCam, mode manuel `8/2/4/6`) et schémas d'architecture logicielle.
2. **`v2/` (Évolution *Physics-Informed*)** — Intégration de **5 lois physiques réelles** (Fick 2D + Neumann, Stefan–Boltzmann + Newton, Acoustique de Laplace, Dynamique de Newton + champs de potentiels $1/d^2$, Loi d'Ohm / LiPo), dataset V2 (`12` variables), Arbre de Décision V2 (`24` feuilles, `98,75 %` Accuracy, `99,50 %` Recall Sécurité), simulateur 2D Pygame V2 (`S1`–`S4` foyer caché localisé en `46` pas, `0` choc mur, `-7,08 °C`, `-20,1 %` courant crête) et benchmark scientifique A/B (`Physique OFF` vs `ON`).

---

## Les 6 étapes d'ingénierie & répartition des branches Git

Chaque membre de l'équipe prend en charge une **étape technique complète (`V1 → V2`)**, sur sa propre branche dédiée avant fusion par Pull Request vers `main` :

| Étape | Membre | Branche Git | Périmètre technique (`V1 → V2`) |
|---|---|---|---|
| **Étape 1** | **Ilyes Zaabouti** | `stage-1/ilyes-pygame-v1-and-architecture` | Simulateur 2D Pygame V1 (`v1/simulation/robot_sim.py`, scénarios `S1`–`S3`), scripts et schémas d'architecture logicielle V1 & physique V2 |
| **Étape 2** | **Eya Jallouli** | `stage-2/eya-datasets-and-eda` | Générateurs et datasets capteurs simulés V1 (`9` var.) & V2 *Physics-Informed* (`12` var.), métriques/EDA **D-Fire**, figure `dataset_analysis.png` et échantillons d'images de test |
| **Étape 3** | **Khaoula Riahi** | `stage-3/khaoula-computer-vision-yolov8n` | Entraînement et optimisation **YOLOv8n** sur D-Fire (notebooks baseline & optimisé), poids PyTorch (`best.pt`), exports légers (`ONNX` / `NCNN`), évaluation CPU locale et planches annotées |
| **Étape 4** | **Iyed Rabhi** | `stage-4/iyed-decision-tree-v1-to-v2` | IA décisionnelle de mouvement V1 (`9` var.) → V2 *Physics-Informed* (`12` var.), benchmark multi-modèles (vs MLP, RF, KNN), modèles `.joblib`, règles `.txt`, notebooks et figures d'évaluation |
| **Étape 5** | **Ahmed Hbaieb** | `stage-5/ahmed-benchmark-ab-and-reports` | Protocole benchmark scientifique A/B (`benchmark_physics_ab.py`, JSON & graphiques comparatifs) et synthèses techniques Markdown V1/V2 |
| **Étape 6** | **Ella Hemdana** | `stage-6/ella-physics-sim-v2-rpi-core` | Cœur physique et simulation V2 : moteur mathématique des **5 lois physiques** (`v2/physics/physical_laws.py`) et application Pygame 2D V2 (`v2/simulation/robot_sim_v2.py`, scénarios `S1`–`S4`, foyer caché, `Phys ON/OFF`, DroidCam) |

---

## Synthèse des gains mesurés (`V1` → `V2 Physics-Informed`)

- **Transport de fumée (Fick 2D + Neumann + $\nabla C$)** : localisation d'un foyer caché derrière une cloison (`S4`) en **`46` pas** avec confirmation YOLOv8n (vs échec complet sans gradient en V1).
- **Thermique (Stefan–Boltzmann + refroidissement de Newton)** : déclenchement anticipé de `RETREAT_SAFE`, **`Tmax = 53,24 °C` vs `60,32 °C`** (**`-7,08 °C`**).
- **Acoustique HC-SR04 (Loi de Laplace)** : erreur à `70 °C` réduite de **`9,73 cm` (`8,11 %`)** à **`0,0 cm` (`0,0 %`)**.
- **Dynamique & évitement (Newton + champs de potentiels $1/d^2$)** : **`0` choc mur** sur 450 pas (vs `6` chocs en V1).
- **Énergie & moteur DC (Loi d'Ohm / LiPo)** : **`-20,1 %` courant crête** (`5,67 A → 4,53 A`) et **`-20,7 %` énergie consommée** (`85,6 → 67,9 mWh`).
- **Arbre de Décision *Physics-Informed* (`12` var. vs `9` var. baseline)** : **`98,75 %` Accuracy** (`+4,50 pts`), **`99,50 %` Recall Sécurité** (`+5,25 pts`), complexité divisée par ~2 (**`24` feuilles**, **`8,5 Ko`**).

---

## Structure du dépôt

```text
depthinkers-smoke-robot/
├── v1/                  # Phase 1 : Simulateur Pygame V1, Datasets, YOLOv8n, Arbre V1, Schémas
├── v2/                  # Phase 2 : Évolution Physics-Informed (5 lois physiques, Arbre V2, Pygame V2, Benchmark A/B)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Démarrage rapide

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Lancer l'application Pygame 2D (V1 baseline ou V2 *Physics-Informed*)
```powershell
python v1/simulation/robot_sim.py
python v2/simulation/robot_sim_v2.py
```

### Exécuter le benchmark A/B des 5 lois physiques (`OFF` vs `ON`)
```powershell
python v2/simulation/benchmark_physics_ab.py
```
