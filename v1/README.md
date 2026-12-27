# Depthinkers V1 — Prototype Baseline (Détection de Fumée & Feu)

> **ESPRIT — 4e Année Ingénierie IA (`G2 - 4IA4`) | Module : Robotique et IA | Encadrant : M. Bilel Charfi**

Première phase du robot mobile autonome combinant **capteurs physiques embarqués** (MQ-2, Flamme IR, 3× HC-SR04, DHT22 via **ESP8266 NodeMCU**), **vision par ordinateur YOLOv8n** sur **Raspberry Pi 4/5** (`ONNX` / `NCNN`) et **Arbre de Décision** (`scikit-learn`, `movement_tree.joblib` / `tree_rules.txt`) pour la navigation autonome sécurisée.

---

## Structure du dossier `v1/`

```text
v1/
├── hardware/
│   ├── BOM_et_Cablage.md          # Nomenclature matérielle, câblage ESP8266/RPi & double rail 5V/LiPo
│   └── esp8266_smoke_flame.ino    # Firmware ESP8266 NodeMCU (AP Wi-Fi ESP8266-FireGuard, JSON /data)
├── simulation/
│   └── robot_sim.py               # Simulateur 2D Pygame (scénarios S1-S3, Upload Photo, DroidCam)
├── ai_vision/
│   ├── weights/                   # Poids YOLOv8n D-Fire (best.pt, best_640.onnx, best_ncnn_640/)
│   ├── samples/                   # Images de test (fire_and_smoke, smoke, no_fire, sunset_glare)
│   ├── evaluate_prototype.py      # Benchmark CPU local & planches annotées YOLOv8n
│   └── rpi_robot_node.py          # Nœud temps réel Raspberry Pi (Vision + Capteurs + Arbre + SafetyOverride)
├── ai_movement/
│   ├── models/                    # movement_tree.joblib, tree_rules.txt
│   ├── generate_dataset.py        # Génération du dataset capteurs + vision (6 000 échantillons, 6 actions)
│   └── train_decision_tree.py     # Entraînement, benchmark vs MLP/RF/KNN & figures
├── data/
│   ├── yolo_dfire_metrics/        # Métriques officielles D-Fire (metrics_summary.json, comparison_*.csv)
│   ├── robot_movement_dataset.csv
│   ├── yolo_local_benchmark.json
│   ├── decision_tree_metrics.json
│   └── simulation_scenarios_log.json
├── notebooks/
│   ├── fire_smoke_detection.ipynb # Référence baseline YOLOv8n + calibration seuils
│   ├── optimize_yolov8n_dfire.ipynb # Entraînement & optimisation YOLOv8n D-Fire (export NCNN)
│   └── movement_decision_tree.ipynb # EDA, benchmark & Arbre de Décision V1
├── docs/
│   ├── figures/                   # Schémas d'architecture, courbes IA, captures S1-S3
│   ├── generate_diagrams.py
│   └── Dossier_Suivi_Depthinkers.md
└── README.md
```

---

## Datasets & Sources (EDA)

| Dataset | Source / Lien officiel | Volume & Répartition | Prétraitements & Résultats clés |
|---|---|---|---|
| **D-Fire (Vision YOLOv8n)** | [GitHub `gaiasd/DFireDataset`](https://github.com/gaiasd/DFireDataset) / [Kaggle YOLO](https://www.kaggle.com/datasets/sayedgamal99/smoke-fire-detection-yolo) | **21 527 images** (`0` label manquant) : Train `14 122`, Val `3 099`, Test `4 306` | `45,7 %` d'images négatives (*hard negatives*, `9 838`) limitant les fausses alarmes à **`1,55 %`**, sur-échantillonnage `+1 914` petits feux, Recall danger **`94,61 %`**. |
| **Capteurs+Vision (Arbre V1)** | `v1/data/robot_movement_dataset.csv` (`v1/ai_movement/generate_dataset.py`) | **6 000 échantillons × 10 col.** (`1 000`/classe, `6` actions) | Split stratifié `80 % / 20 %` + CV 5-fold → Arbre V1 **`98,42 %` Accuracy**, `46` feuilles, règles `tree_rules.txt`. |

---

## Commandes de reproduction (depuis la racine du dépôt)

```powershell
# Simulateur interactif 2D V1 (S1-S3, Upload Photo [U], DroidCam [L], Manuel 8/2/4/6)
python v1/simulation/robot_sim.py
python v1/simulation/robot_sim.py --record-scenarios

# Évaluation Vision YOLOv8n & IA Mouvement V1
python v1/ai_vision/evaluate_prototype.py
python v1/ai_movement/generate_dataset.py
python v1/ai_movement/train_decision_tree.py
python v1/docs/generate_diagrams.py

# Test du nœud Raspberry Pi sans matériel physique
python v1/ai_vision/rpi_robot_node.py --source v1/ai_vision/samples/fire_and_smoke.jpg --mock-sensors --headless --max-frames 5
```
