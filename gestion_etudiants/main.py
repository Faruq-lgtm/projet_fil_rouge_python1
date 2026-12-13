# PROJET FIL ROUGE PYTHON - GESTION DES ETUDIANTS


AGE_MINIMUM = 16


def saisir_etudiant():
    matricule = input("Matricule : ").strip().upper()
    if matricule == "":
        print("Erreur : le matricule est obligatoire.")
        return None
    if matricule in liste_matricules():
        print("Erreur : ce matricule existe déjà.")
        return None

    nom = input("Nom : ").strip().upper()
    prenom = input("Prénom : ").strip().title()
    age_saisi = input("Âge : ").strip()
    print("Filières :", ", ".join(FILIERES))
    filiere = normaliser_filiere(input("Filière : ").strip())

    if nom == "" or prenom == "":
        print("Erreur : le nom et le prénom sont obligatoires.")
    elif not age_saisi.isdecimal():
        print("Erreur : l'âge doit être un nombre entier.")
    elif int(age_saisi) < AGE_MINIMUM:
        print("Erreur : l'âge minimum est de", AGE_MINIMUM, "ans.")
    elif filiere not in FILIERES:
        print("Erreur : filière inexistante.")
    else:
        return creer_etudiant(matricule, nom, prenom, int(age_saisi), filiere)
    return None


def afficher_un_etudiant(etudiant):
    print("Matricule :", etudiant["matricule"])
    print("Nom       :", etudiant["nom"])
    print("Prénom    :", etudiant["prenom"])
    print("Âge       :", etudiant["age"])
    print("Filière   :", etudiant["filiere"])


def afficher_menu():
    print("\n========================================")
    print("          GESTION DES ETUDIANTS")
    print("========================================")
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("8. Afficher un étudiant par son indice")
    print("9. Vérifier si un étudiant est dans la liste")
    print("10. Trier les étudiants")
    print("11. Nombre total d'étudiants")
    print("========================================")


def creer_etudiant(matricule, nom, prenom, age, filiere):
    return {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere,
    }


FILIERES = ("GELO", "SRT", "DevWeb")


def afficher_filieres():
    print("Filières disponibles :", ", ".join(FILIERES))
    print("Nombre de filières :", len(FILIERES))


def normaliser_filiere(saisie):
    for filiere in FILIERES:
        if saisie.lower() == filiere.lower():
            return filiere
    return saisie


etudiants = []


def liste_matricules():
    matricules = []
    for etudiant in etudiants:
        matricules.append(etudiant["matricule"])
    return matricules


def saisir_matricule():
    return input("Matricule : ").strip().upper()


def ajouter_etudiants():
    continuer = "o"
    while continuer == "o":
        print("\n========== AJOUTER UN ETUDIANT ==========")
        etudiant = saisir_etudiant()
        if etudiant is not None:
            etudiants.append(etudiant)
            print("\nÉtudiant enregistré avec succès !")
            print("\n========== RESUME ==========")
            afficher_un_etudiant(etudiant)
        continuer = input("\nAjouter un autre étudiant ? (o/n) : ").strip().lower()


def afficher_etudiants():
    print("\n========== LISTE DES ETUDIANTS ==========")
    if len(etudiants) == 0:
        print("Aucun étudiant enregistré.")
    else:
        for i in range(len(etudiants)):
            print("\nIndice :", i)
            afficher_un_etudiant(etudiants[i])
        print()
        nombre_etudiants()


def nombre_etudiants():
    print("Nombre total d'étudiants :", len(etudiants))


def rechercher_etudiant():
    matricule = saisir_matricule()
    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            print("\n========== ETUDIANT TROUVE ==========")
            afficher_un_etudiant(etudiant)
            return
    print("Aucun étudiant ne possède ce matricule.")


def afficher_etudiant_indice():
    if len(etudiants) == 0:
        print("Aucun étudiant enregistré.")
        return

    saisie = input("Indice de l'étudiant (à partir de 0) : ").strip()
    if saisie.isdecimal() and int(saisie) < len(etudiants):
        afficher_un_etudiant(etudiants[int(saisie)])
    else:
        print("Erreur : indice invalide.")


def verifier_appartenance():
    if saisir_matricule() in liste_matricules():
        print("Cet étudiant appartient à la liste.")
    else:
        print("Cet étudiant n'appartient pas à la liste.")


def trier_etudiants():
    if len(etudiants) == 0:
        print("Aucun étudiant à trier.")
        return

    criteres = {"1": "nom", "2": "prenom", "3": "age", "4": "matricule", "5": "filiere"}
    print("\n1. Nom  2. Prénom  3. Âge  4. Matricule  5. Filière")
    choix_tri = input("Votre choix : ").strip()

    if choix_tri not in criteres:
        print("Critère invalide.")
        return

    cle = criteres[choix_tri]

    for i in range(len(etudiants)):
        for j in range(len(etudiants) - i - 1):
            if etudiants[j][cle] > etudiants[j + 1][cle]:
                temporaire = etudiants[j]
                etudiants[j] = etudiants[j + 1]
                etudiants[j + 1] = temporaire

    print("Étudiants triés avec succès !")
    afficher_etudiants()


print("Bienvenue dans l'application de gestion des étudiants !")
afficher_filieres()

while True:
    afficher_menu()
    choix = input("Votre choix : ").strip()

    if choix == "1":
        ajouter_etudiants()
    elif choix == "2":
        afficher_etudiants()
    elif choix == "3":
        rechercher_etudiant()
    elif choix == "4":
        print("Fonctionnalité prévue pour la partie 6.")
    elif choix == "5":
        print("Fonctionnalité prévue pour la partie 7.")
    elif choix == "6":
        print("Fonctionnalité prévue pour la partie 8.")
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
