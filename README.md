# MountainCar : apprentissage par renforcement

Reproduction puis amélioration de l'article de Chavali et al. (IEEE MysuruCon 2022).

## Contenu
- `MountainCar_QLearning_v7.ipynb` : expériences (Q-learning, SARSA, recherche d'hyperparamètres, tile coding, IA explicable).
- `interface.html` : interface éducative, à ouvrir dans un navigateur.
- `requirements.txt` : bibliothèques Python.

## Lancer
    pip install -r requirements.txt
    jupyter notebook MountainCar_QLearning_v7.ipynb

La première exécution dure environ 40 minutes. Le notebook crée le dossier `cache/`, le GIF de l'agent et ses poids.

L'interface est indépendante du notebook : elle entraîne son propre agent Q-learning tabulaire dans le navigateur.
