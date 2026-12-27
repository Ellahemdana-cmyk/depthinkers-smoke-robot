# Depthinkers — Robot Mobile Autonome de Détection de Fumée & Feu (`V1 → V2 Physics-Informed`)

> **ESPRIT — 4e Année Ingénierie IA (`G2 - 4IA4`) | Module : Robotique et IA | Encadrant : M. Bilel Charfi**

Projet d'ingénierie robotique complet articulé en **deux phases de développement successives** :
1. **`v1/` (Prototype Baseline)** — Architecture matérielle **Raspberry Pi 4/5 + ESP8266 NodeMCU (`esp8266_smoke_flame.ino`)** avec câblage double-rail, jeux de données capteurs (`6 000 × 9`) & vision **D-Fire** (`21 527` images), modèle embarqué **YOLOv8n** (`ONNX` / `NCNN`), Arbre de Décision V1 (`movement_tree.joblib`, `tree_rules.txt`, `46` feuilles), simulateur 2D Pygame (`S1`–`S3`) et nœud temps réel Raspberry Pi avec garde-fous `SafetyOverride`.
2. **`v2/` (Évolution *Physics-Informed*)** — Intégration de **5 lois physiques réelles** (Fick 2D + Neumann, Stefan–Boltzmann + Newton, Acoustique de Laplace, Dynamique de Newton + champs de potentiels $1/d^2$, Loi d'Ohm / LiPo), dataset V2 (`12` variables), Arbre de Décision V2 (`24` feuilles, `98,75 %` Accuracy, `99,50 %` Recall Sécurité), simulateur V2 (`S1`–`S4` foyer caché localisé en `46` pas, `0` choc mur, `-7,08 °C`, `-20,1 %` courant crête) et benchmark scientifique A/B (`Physique OFF` vs `ON`).

---

## Les 6 étapes d'ingénierie & répartition des branches Git

Chaque membre de l'équipe prend en charge une **étape technique complète de bout en bout (`V1 → V2`)**, sur sa propre branche dédiée avant fusion par Pull Request vers `main` :

| Étape | Membre | Branche Git | Périmètre technique (`V1 → V2`) |
|---|---|---|---|
| **Étape 1** | **Ilyes Zaabouti** | `stage-1/ilyes-hardware-esp8266-architecture` | Architecture matérielle double-rail, nomenclature & câblage ESP8266/RPi, firmware ESP8266 NodeMCU (`esp8266_smoke_flame.ino`), scripts et schémas d'architecture V1/V2 |
| **Étape 2** | **Eya Jallouli** | `stage-2/eya-datasets-and-eda` | Générateurs et datasets capteurs V1 (`9` var.) & V2 *Physics-Informed* (`12` var.), métriques/EDA **D-Fire**, figure `dataset_analysis.png` et échantillons d'images de test |
| **Étape 3** | **Khaoula Riahi** | `stage-3/khaoula-computer-vision-yolov8n` | Entraînement et optimisation **YOLOv8n** sur D-Fire (notebooks baseline & optimisé), poids PyTorch (`best.pt`), exports edge Raspberry Pi (`ONNX` / `NCNN`), évaluation CPU locale et planches annotées |
| **Étape 4** | **Iyed Rabhi** | `stage-4/iyed-decision-tree-v1-to-v2` | IA décisionnelle de mouvement V1 (`9` var.) → V2 *Physics-Informed* (`12` var.), benchmark multi-modèles (vs MLP, RF, KNN), modèles `.joblib`, règles `.txt`, notebooks et figures d'évaluation |
| **Étape 5** | **Ahmed Hbaieb** | `stage-5/ahmed-sim-v1-and-benchmark-ab` | Simulateur 2D Pygame V1 (`S1`–`S3`), protocole de benchmark A/B (`Physique OFF` vs `ON` sur les 5 lois), figures comparatives et synthèses techniques Markdown V1/V2 |
| **Étape 6** | **Ella Hemdana** | `stage-6/ella-physics-sim-v2-rpi-core` | Cœur robotique temps réel : moteur mathématique des **5 lois physiques** (`v2/physics/physical_laws.py`), simulateur 2D Pygame V2 (`S1`–`S4`, foyer caché, `Phys ON/OFF`, DroidCam) et nœud embarqué Raspberry Pi (`SafetyOverride`) |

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
├── v1/                  # Phase 1 : Prototype Baseline (Hardware ESP8266/RPi, Datasets, YOLOv8n, Arbre V1, Sim V1, RPi)
├── v2/                  # Phase 2 : Évolution Physics-Informed (5 lois physiques, Arbre V2, Sim V2, Benchmark A/B)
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

### Lancer la simulation V1 (baseline) ou V2 (*Physics-Informed*)
```powershell
python v1/simulation/robot_sim.py
python v2/simulation/robot_sim_v2.py
```

### Exécuter le benchmark A/B des 5 lois physiques (`OFF` vs `ON`)
```powershell
python v2/simulation/benchmark_physics_ab.py
```

### Tester le nœud embarqué Raspberry Pi sans matériel physique
```powershell
python v1/ai_vision/rpi_robot_node.py --source v1/ai_vision/samples/fire_and_smoke.jpg --mock-sensors --headless --max-frames 5
```
