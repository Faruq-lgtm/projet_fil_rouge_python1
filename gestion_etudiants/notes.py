from etudiants import trouver_etudiant

MATIERES = ("Python", "Mathématiques", "Anglais")
SEUIL_ADMISSION = 10

moyenne_3_notes = lambda a, b, c: (a + b + c) / 3


def saisir_une_note(matiere):
    while True:
        texte = input("Note en " + matiere + " (0 à 20) : ").strip().replace(",", ".")
        if texte.replace(".", "", 1).isdecimal():
            note = float(texte)
            if 0 <= note <= 20:
                return note
        print("Erreur : saisissez un nombre entre 0 et 20.")


def saisir_notes():
    etudiant = trouver_etudiant(input("Matricule : ").strip().upper())
    if etudiant is None:
        print("Aucun étudiant ne possède ce matricule.")
        return

    notes = {}
    for matiere in MATIERES:
        notes[matiere] = saisir_une_note(matiere)
    etudiant["notes"] = notes
    print("Notes enregistrées. Moyenne :", f"{calculer_moyenne(notes):.2f}")


def calculer_moyenne(notes):
    return sum(notes.values()) / len(notes)


def generer_bulletin():
    etudiant = trouver_etudiant(input("Matricule : ").strip().upper())
    if etudiant is None:
        print("Aucun étudiant ne possède ce matricule.")
        return
    if not etudiant.get("notes"):
        print("Cet étudiant n'a pas encore de notes (option 4).")
        return

    moyenne = calculer_moyenne(etudiant["notes"])
    if moyenne >= SEUIL_ADMISSION:
        decision = "ADMIS"
    else:
        decision = "AJOURNE"

    print("\n==================================")
    print("         BULLETIN DE NOTES")
    print("==================================")
    print("Matricule :", etudiant["matricule"])
    print("Nom       :", etudiant["nom"])
    print("Prénom    :", etudiant["prenom"])
    print()
    print(f"{'Matières':<20}{'Notes':>6}")
    print("-" * 34)
    for matiere, note in etudiant["notes"].items():
        print(f"{matiere:<20}{note:>6.2f}")
    print("-" * 34)
    print(f"{'Moyenne générale':<20}{moyenne:>6.2f}")
    print("Décision :", decision)
    print("==================================")
