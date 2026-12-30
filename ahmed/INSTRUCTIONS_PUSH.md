# Instructions de Push GitHub — Ahmed Hbaieb (Étape 5)

> **Rôle :** Protocole Benchmark A/B (V1 vs V2) & Rapports Techniques Markdown
> **Dépôt :** `https://github.com/Ellahemdana-cmyk/depthinkers-smoke-robot`
> **Branche assignée :** `stage-5/ahmed-benchmark-ab-and-reports`
> **Message de commit :** `feat(benchmark,docs): protocole benchmark scientifique A/B (V1 vs V2) et rapports techniques Markdown`

## Fichiers inclus dans ce dossier (`files/` — 7 fichiers)

- `v1/docs/Dossier_Suivi_Depthinkers.md`
- `v2/data/physics_ab_benchmark.json`
- `v2/docs/Comparaison_V1_vs_V2_Optimisations_Depthinkers.md`
- `v2/docs/Dossier_Physique_V2_Depthinkers.md`
- `v2/docs/figures/physics_ab_comparison.png`
- `v2/docs/figures/v1_vs_v2_optimization_summary.png`
- `v2/simulation/benchmark_physics_ab.py`

---

## Étape 1 — Accepter l'invitation Collaborator

Ouvre l'invitation GitHub envoyée par Ella (e-mail ou notifications GitHub) pour le dépôt **`Ellahemdana-cmyk/depthinkers-smoke-robot`** et clique sur **Accept invitation**.

## Étape 2 — Vérifier ton identité Git (ton propre compte GitHub)

Assure-toi que Git utilise bien **ton nom** et **l'adresse e-mail associée à ton compte GitHub** :

```bash
git config --global user.name
git config --global user.email
```

Si besoin, mets-les à jour :

```bash
git config --global user.name "Ton Nom Complet"
git config --global user.email "ton.email@exemple.com"
```

## Étape 3 — Cloner le dépôt, créer ta branche, copier tes fichiers et pousser

Place-toi dans le dossier décompressé `ahmed` (celui qui contient `files/` et ce fichier `INSTRUCTIONS_PUSH.md`).

### Option A : PowerShell (Windows)

```powershell
git clone https://github.com/Ellahemdana-cmyk/depthinkers-smoke-robot.git
cd depthinkers-smoke-robot
git checkout -b stage-5/ahmed-benchmark-ab-and-reports
Copy-Item -Path "..\files\*" -Destination "." -Recurse -Force
git status
git add .
git commit -m "feat(benchmark,docs): protocole benchmark scientifique A/B (V1 vs V2) et rapports techniques Markdown"
git push -u origin stage-5/ahmed-benchmark-ab-and-reports
```

### Option B : Git Bash (Windows / macOS / Linux)

```bash
git clone https://github.com/Ellahemdana-cmyk/depthinkers-smoke-robot.git
cd depthinkers-smoke-robot
git checkout -b stage-5/ahmed-benchmark-ab-and-reports
cp -r ../files/* .
git status
git add .
git commit -m "feat(benchmark,docs): protocole benchmark scientifique A/B (V1 vs V2) et rapports techniques Markdown"
git push -u origin stage-5/ahmed-benchmark-ab-and-reports
```

> **Note :** Connecte-toi avec **ton propre compte GitHub** si Git demande une authentification.

## Étape 4 — Ouvrir ta Pull Request

Une fois le `git push` réussi, ouvre ce lien direct puis clique sur **Create pull request** :

https://github.com/Ellahemdana-cmyk/depthinkers-smoke-robot/compare/main...stage-5/ahmed-benchmark-ab-and-reports?expand=1

Ella fusionnera ensuite ta Pull Request dans `main` en conservant ta branche visible.
