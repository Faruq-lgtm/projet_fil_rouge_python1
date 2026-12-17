from etudiants import etudiants
from notes import SEUIL_ADMISSION, calculer_moyenne


def statistiques_classe():
    moyennes = []
    admis = 0
    for etudiant in etudiants:
        if etudiant.get("notes"):
            moyenne = calculer_moyenne(etudiant["notes"])
            moyennes.append(moyenne)
            if moyenne >= SEUIL_ADMISSION:
                admis += 1

    print("\n==================================")
    print("     STATISTIQUES DE LA CLASSE")
    print("==================================")
    print("Nombre d'étudiants :", len(etudiants))
    print("Étudiants évalués :", len(moyennes))
    if len(moyennes) == 0:
        print("Aucune note enregistrée : pas de statistiques.")
        print("==================================")
        return

    print("Étudiants admis :", admis)
    print("Étudiants ajournés :", len(moyennes) - admis)
    print(f"Moyenne de la classe : {sum(moyennes) / len(moyennes):.2f}")
    print(f"Meilleure moyenne : {max(moyennes):.2f}")
    print(f"Plus faible moyenne : {min(moyennes):.2f}")
    print("Étudiants ayant une moyenne >= 15 :")
    for etudiant in etudiants:
        if etudiant.get("notes") and calculer_moyenne(etudiant["notes"]) >= 15:
            print(
                f"- {etudiant['prenom']} {etudiant['nom']} : {calculer_moyenne(etudiant['notes']):.2f}"
            )
    print("==================================")
