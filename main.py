import json
import os
from datetime import datetime


TASKS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.json")


def load_tasks(file_path=TASKS_FILE):
    """Charge la liste des tâches depuis un fichier JSON."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            tasks = json.load(file)

        if isinstance(tasks, list):
            return tasks

        print("Le fichier JSON ne contient pas une liste de tâches.")
        return []
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Le fichier JSON est invalide. La liste démarre vide.")
        return []
    except OSError as error:
        print(f"Impossible de lire le fichier : {error}")
        return []


def save_tasks(tasks, file_path=TASKS_FILE):
    """Enregistre les tâches dans un fichier JSON."""
    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(tasks, file, ensure_ascii=False, indent=4)
        return True
    except OSError as error:
        print(f"Impossible d'enregistrer les tâches : {error}")
        return False


def create_task(tasks, title, description):
    """Crée une tâche, l'ajoute à la liste et la retourne."""
    new_id = 1
    for task in tasks:
        if isinstance(task.get("id"), int) and task["id"] >= new_id:
            new_id = task["id"] + 1

    task = {
        "id": new_id,
        "title": title,
        "description": description,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": "En attente",
    }
    tasks.append(task)
    return task


def search_tasks(tasks, title):
    """Retourne les tâches dont le titre contient le texte recherché."""
    results = []
    search_text = title.casefold()
    for task in tasks:
        if search_text in task.get("title", "").casefold():
            results.append(task)
    return results


def find_task_by_id(tasks, task_id):
    """Retourne une tâche à partir de son identifiant, ou None."""
    for task in tasks:
        if task.get("id") == task_id:
            return task
    return None


def update_task(tasks, task_id, title, description):
    """Met à jour le titre et la description d'une tâche."""
    task = find_task_by_id(tasks, task_id)
    if task is None:
        return False

    task["title"] = title
    task["description"] = description
    return True


def delete_task(tasks, task_id):
    """Supprime une tâche de la liste."""
    task = find_task_by_id(tasks, task_id)
    if task is None:
        return False

    tasks.remove(task)
    return True


def mark_task_completed(tasks, task_id):
    """Marque une tâche comme terminée."""
    task = find_task_by_id(tasks, task_id)
    if task is None:
        return False

    task["status"] = "Terminée"
    return True


def filter_tasks(tasks, status):
    """Retourne les tâches correspondant au statut demandé."""
    results = []
    for task in tasks:
        if task.get("status") == status:
            results.append(task)
    return results


def display_tasks(tasks):
    """Affiche une liste de tâches de façon lisible."""
    if not tasks:
        print("Aucune tâche à afficher.")
        return

    for task in tasks:
        print(f"\nID : {task.get('id')}")
        print(f"Titre : {task.get('title', '')}")
        print(f"Description : {task.get('description', '')}")
        print(f"Date de création : {task.get('created_at', '')}")
        print(f"Statut : {task.get('status', 'En attente')}")


def read_task_id():
    """Demande un identifiant numérique et gère les saisies invalides."""
    try:
        return int(input("Identifiant de la tâche : "))
    except ValueError:
        print("Veuillez saisir un identifiant numérique.")
        return None


def show_menu():
    print("\n========== GESTION DES TACHES ==========")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Terminer une tâche")
    print("7. Afficher les tâches terminées")
    print("8. Afficher les tâches en attente")
    print("0. Quitter")


def main():
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("\nChoisir une option : ").strip()

        if choice == "1":
            title = input("Titre : ").strip()
            if not title:
                print("Le titre ne peut pas être vide.")
                continue
            description = input("Description : ").strip()
            task = create_task(tasks, title, description)
            if save_tasks(tasks):
                print(f"Tâche ajoutée avec l'identifiant {task['id']}.")

        elif choice == "2":
            display_tasks(tasks)

        elif choice == "3":
            title = input("Titre à rechercher : ").strip()
            display_tasks(search_tasks(tasks, title))

        elif choice == "4":
            task_id = read_task_id()
            if task_id is None:
                continue
            task = find_task_by_id(tasks, task_id)
            if task is None:
                print("Tâche introuvable.")
                continue
            title = input(f"Nouveau titre [{task['title']}] : ").strip()
            description = input(
                f"Nouvelle description [{task['description']}] : "
            ).strip()
            if not title:
                title = task["title"]
            if not description:
                description = task["description"]
            update_task(tasks, task_id, title, description)
            if save_tasks(tasks):
                print("Tâche modifiée.")

        elif choice == "5":
            task_id = read_task_id()
            if task_id is None:
                continue
            if delete_task(tasks, task_id):
                if save_tasks(tasks):
                    print("Tâche supprimée.")
            else:
                print("Tâche introuvable.")

        elif choice == "6":
            task_id = read_task_id()
            if task_id is None:
                continue
            if mark_task_completed(tasks, task_id):
                if save_tasks(tasks):
                    print("Tâche marquée comme terminée.")
            else:
                print("Tâche introuvable.")

        elif choice == "7":
            display_tasks(filter_tasks(tasks, "Terminée"))

        elif choice == "8":
            display_tasks(filter_tasks(tasks, "En attente"))

        elif choice == "0":
            print("Au revoir !")
            break

        else:
            print("Option invalide. Choisissez un nombre entre 0 et 8.")


if __name__ == "__main__":
    main()
