from etudiants import (
    afficher_etudiant_indice,
    afficher_etudiants,
    afficher_filieres,
    ajouter_etudiant,
    nombre_etudiants,
    rechercher_etudiant,
    trier_etudiants,
    verifier_appartenance,
)
from menu import afficher_menu
from notes import generer_bulletin, moyenne_3_notes, saisir_notes
from statistiques import statistiques_classe

print("Test lambda : moyenne de 15, 12 et 16 =", f"{moyenne_3_notes(15, 12, 16):.2f}")

print("Bienvenue dans l'application de gestion des étudiants !")
afficher_filieres()

while True:
    afficher_menu()
    choix = input("Votre choix : ").strip()

    if choix == "1":
        ajouter_etudiant()
    elif choix == "2":
        afficher_etudiants()
    elif choix == "3":
        rechercher_etudiant()
    elif choix == "4":
        saisir_notes()
    elif choix == "5":
        generer_bulletin()
    elif choix == "6":
        statistiques_classe()
    elif choix == "7":
        print("\nMerci d'avoir utilisé notre application. Au revoir.")
        break
    elif choix == "8":
        afficher_etudiant_indice()
    elif choix == "9":
        verifier_appartenance()
    elif choix == "10":
        trier_etudiants()
    elif choix == "11":
        nombre_etudiants()
    else:
        print("Choix invalide. Veuillez réessayer.")
