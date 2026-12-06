# Gestion des tâches en Python

Petit gestionnaire de tâches en ligne de commande réalisé avec Python 3 et des modules standards. Les tâches sont conservées dans `tasks.json`.

## Fonctionnalités

- Ajouter, afficher, rechercher, modifier et supprimer une tâche.
- Marquer une tâche comme terminée.
- Filtrer les tâches terminées ou en attente.
- Sauvegarder les données en JSON pour les retrouver au prochain lancement.
- Vérifier les saisies numériques et gérer un fichier JSON absent ou invalide.

Chaque tâche contient un identifiant, un titre, une description, une date de création et un statut (`En attente` ou `Terminée`). La recherche de titre ignore les majuscules et accepte une partie du titre.

## Prérequis

Python 3. Aucun paquet externe n'est nécessaire.

## Lancement

Ouvrir un terminal dans le dossier du projet puis lancer :

```bash
python main.py
```

Sur certains systèmes, utiliser `python3 main.py`.

Le fichier `tasks.json` est créé dans le dossier du projet et mis à jour après chaque ajout, modification, suppression ou changement de statut. Si ce fichier est absent, l'application démarre avec une liste vide. Si son contenu JSON est invalide, un message est affiché et l'application démarre également avec une liste vide.
