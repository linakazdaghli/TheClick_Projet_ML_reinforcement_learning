# Q-learning sur MountainCar

Une voiture au moteur trop faible doit apprendre à reculer pour prendre de l’élan et atteindre le drapeau. Ce projet reproduit l’article de Chavali, Kandavalli, Sugash et Amudha (2022), propose des améliorations, puis permet d’essayer l’agent dans une interface web.

## Structure du dépôt

```
├── README.md
├── requirements.txt
├── Interface/
│   ├── lancer.py
│   └── MountainCar_QLearning_v7.ipynb
└── Docs/
    ├── Rapport_MountainCar.pdf
    └── presentation.pptx
```

| Fichier | Rôle |
|---|---|
| `Interface/MountainCar_QLearning_v7.ipynb` | Notebook complet : reproduction, améliorations et page de l’interface |
| `Interface/lancer.py` | Lance l’interface sur son ordinateur à partir du notebook |
| `requirements.txt` | Bibliothèques nécessaires à `lancer.py` |
| `Docs/` | Rapport et présentation |

## Le problème

| Élément | Description |
|---|---|
| État | Position (de −1,2 à 0,6) et vitesse (de −0,07 à 0,07) |
| Actions | Pousser à gauche, ne rien faire, pousser à droite |
| Récompense | −1 à chaque pas |
| Fin d’un essai | Drapeau atteint (position ≥ 0,5) ou 200 pas |
| Seuil de réussite | Score moyen de −110 ou mieux |

## Lancer l’interface sur son ordinateur

Depuis la racine du dépôt, taper :

```bash
python -m pip install -r requirements.txt
cd Interface
python lancer.py
```

Ouvrir http://localhost:8001. Garder le terminal ouvert, puis faire `Ctrl+C` pour arrêter.

Le fichier du notebook doit rester à côté de `lancer.py`, avec un nom commençant par `MountainCar`.

## Refaire toute l’étude

Importer le notebook dans [Google Colab](https://colab.research.google.com), puis utiliser **Exécution → Tout exécuter**. L’exécution peut être longue.

## Utiliser l’interface

1. Cliquer sur **Regarder la voiture** pour la voir agir au hasard.
2. Choisir un caractère (un réglage de l’article).
3. Choisir la grille (12 × 12 ou 50 × 50) et le nombre d’essais.
4. Cliquer sur **Entraîner la voiture** et attendre la fin du calcul.
5. Observer le score, la courbe, la carte des décisions et les explications.

| Caractère | α minimal | decay | ε minimal | γ |
|---|---|---|---|---|
| La sage (base) | 0,008 | 100 | 0,01 | 0,99 |
| La myope | 0,008 | 100 | 0,01 | 0,55 |
| La pressée | 0,008 | 10 | 0,01 | 0,99 |
| La tête en l’air | 0,008 | 100 | 0,1 | 0,99 |
| La vive | 0,05 | 100 | 0,01 | 0,99 |

## Comment ça marche

L’agent garde une table de notes (valeurs Q) et la corrige après chaque action :

```
Q(s,a) ← Q(s,a) + α [ r + γ max Q(s′,a′) − Q(s,a) ]
```

- L’interface envoie le réglage choisi au serveur Python.
- Python entraîne l’agent avec `entrainer_table` (graine 0) et l’évalue avec `evaluer_table` sur 1 000 essais.
- Le navigateur reçoit la table, la courbe et le score, puis anime la voiture.

## Résultats principaux

Moyennes sur 10 entraînements de 500 000 essais (plus le score est proche de 0, mieux c’est) :

| Réglage | Article | Grille 12 × 12 | Grille 50 × 50 |
|---|---|---|---|
| Base | −108 | −151,8 | −116,6 |
| γ = 0,55 | −200 | −170,7 | −143,8 |
| decay = 10 | −109 | −148,6 | −118,3 |
| ε = 0,1 | −166 | −156,6 | −119,0 |
| α = 0,05 | −164 | −152,5 | −114,6 |

- Avec la grille 12 × 12, les scores de l’article ne sont pas reproduits.
- En 50 × 50, Q-learning (−116,6) et SARSA (−117,1) donnent des résultats très proches.
- Avec 2 000 000 d’essais (5 entraînements), le réglage de base en 50 × 50 atteint −104,6.
- Le tile coding atteint −101,6 avec seulement 3 000 essais.

## Limites

- L’interface utilise uniquement le Q-learning tabulaire, pas le tile coding.
- L’article ne donne pas la formule de diminution de α et ε : celle utilisée ici est une hypothèse.
- L’interface fait un seul entraînement, son score peut donc différer des moyennes ci-dessus.
- La courbe s’affiche seulement à la fin de l’entraînement.

## En cas de problème

| Problème | Solution |
|---|---|
| `No module named 'numpy'`, `'numba'` ou `'joblib'` | Relancer la commande d’installation |
| `Notebook introuvable` | Placer le notebook dans `Interface/` |
| La page `localhost:8001` ne s’ouvre pas | Vérifier que `python lancer.py` tourne toujours |
| « Entraînement impossible » | Lire l’erreur dans le terminal, puis relancer `lancer.py` |

## Référence

Chavali, Kandavalli, Sugash, Amudha (2022). *Modelling a Reinforcement Learning Agent For Mountain Car*. La référence complète figure à la fin du notebook.
