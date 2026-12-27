# Depthinkers V2 — Évolution *Physics-Informed* (5 Lois Physiques)

> **ESPRIT — 4e Année Ingénierie IA (`G2 - 4IA4`) | Module : Robotique et IA | Encadrant : M. Bilel Charfi**

Seconde phase du projet enrichissant la baseline `v1/` avec **5 modèles de lois physiques réelles** (Fick 2D, Stefan–Boltzmann/Newton, Laplace, Newton/Potentiels, Loi d'Ohm/LiPo) et un benchmark quantitatif A/B (`Physique OFF` vs `ON`).

---

## Les 5 lois physiques intégrées et leur gain prouvé (`benchmark_physics_ab.py`)

1. **Loi de Fick 2D (`FickAdvectionDiffusion2D`) + Chimiotaxie $\nabla C$ :** diffusion–advection avec conditions de **Neumann** ($\partial C/\partial n = 0$) sur les murs/cloisons → localisation d'un **foyer caché derrière une cloison (`S4`) en `46` pas** avec YOLOv8n (vs échec complet en mode V1 sans gradient).
2. **Rayonnement de Stefan–Boltzmann & Refroidissement de Newton (`ThermalRadiationModel`) :** calcule $q_{\text{rad}}\;[\text{kW/m}^2]$ et $r_{\text{crit}} = 0.75\;\text{m}$, déclenchant `RETREAT_SAFE` avant la surchauffe (`Tmax = 53,24 °C` vs `60,32 °C`, **`-7,08 °C`**).
3. **Acoustique des ultrasons HC-SR04 (`UltrasonicAcousticsModel` — Loi de Laplace) :** compense $c(T) = 331.3 + 0.606\,T$ dans l'air chaud d'incendie → erreur à `70 °C` réduite de **`9,73 cm` (`8,11 %`) à `0,0 cm` (`0,0 %`)**.
4. **Dynamique de Newton & Champs de Potentiels ($1/d^2$) (`NewtonDynamicsAndPotentialField`) :** évitement fluide et freinage $v^2/(2a_{\max})$ → **`0` choc mur** sur 450 pas (vs `6` chocs en V1).
5. **Loi d'Ohm / Moteur DC & Énergie LiPo (`ElectromechanicalPowerModel`) :** réduction des pics de courant d'inversion → **`-20,1 %` courant crête** (`5.67 A → 4.53 A`) et **`-20,7 %` d'énergie** (`85.6 → 67.9 mWh`).
6. **IA #2 Physics-Informed (`12` variables) :** en ajoutant $\|\nabla C\|$, $\frac{dC}{dt}$ et $q_{\text{rad}}$ aux 9 capteurs+YOLO, l'Arbre de Décision passe de **`94,25 %` à `98,75 %` d'Accuracy (`+4,50 pts`)** et **`99,50 %` de Recall Sécurité (`+5,25 pts`)** avec seulement `24` feuilles (`8,5 Ko`).

---

## Démarrage rapide (depuis la racine du dépôt)

### 1. Lancer le simulateur interactif V2
```powershell
python v2/simulation/robot_sim_v2.py
```

**Commandes interactives en direct :**
- **`S1:Patrouille`**, **`S2:Fumée`**, **`S3:Feu`**, **`S4:Caché 2D`** (touches `F1`..`F4`, `1`..`4` en mode Auto)
- **`Phys: ON/OFF` (`P`)** : basculer entre le modèle **Physics-Informed V2** et le comportement **V1 naïf**
- **`Vent: ON/OFF` (`V`)** : activer/couper l'advection du panache de fumée
- **`+ Upload Photo (U)`** / **Glisser-Déposer**, **`Cam Tel (L)`** (**DroidCam** `:4747/video` ou `--camera <IP|0>`), **`Cam 2D (C)`**
- **`8` / `2` / `4` / `6`** (ou Flèches) : pilotage manuel (`M` pour revenir en Auto)

### 2. Reproduire le dataset, l'IA V2, les scénarios et le benchmark A/B
```powershell
python v2/ai_movement/generate_dataset_v2.py
python v2/ai_movement/train_decision_tree_v2.py
python v2/simulation/robot_sim_v2.py --record-scenarios
python v2/simulation/benchmark_physics_ab.py
python v2/docs/generate_diagrams_v2.py
```

---

## Contenu de `v2/`

- `physics/` : implémentation autonome des 5 lois physiques (`physical_laws.py`)
- `ai_movement/` : génération du dataset V2 (`12` var.), entraînement de l'Arbre V2, `movement_tree_v2.joblib`, `tree_rules_v2.txt`, `tree_rules_arduino_v2.h`
- `ai_vision/` : poids YOLOv8n (`weights/best.pt`) et échantillons de test (`samples/`)
- `simulation/` : simulateur 2D interactif (`robot_sim_v2.py`) et benchmark A/B (`benchmark_physics_ab.py`)
- `data/` : `robot_movement_dataset_v2.csv` (`6 000` lignes) et métriques JSON
- `notebooks/` : `movement_decision_tree_v2_physics.ipynb` et `optimize_yolov8n_dfire.ipynb`
- `docs/` : synthèse technique `Dossier_Physique_V2_Depthinkers.md`, rapport `Comparaison_V1_vs_V2_Optimisations_Depthinkers.md`, script `generate_diagrams_v2.py` et `figures/`
