MAX_WIDTH = 100

dictionnaire_phrases = {
    "bloc_1": [
        {"texte": "Le code propre facilite la maintenance", "afficher": True}
    ],
    "bloc_2": [
        {"texte": "Tester souvent évite beaucoup d erreurs", "afficher": True},
        {"texte": "Cette phrase ne doit pas s afficher", "afficher": False}
    ],
    "bloc_3": [
        {"texte": "Cette phrase ne doit pas s afficher", "afficher": True},
        {"texte": "Un bon code doit rester simple et clair", "afficher": False},
        {"texte": "La simplicité améliore la qualité du code", "afficher": True},
        {"texte": "Refactoriser améliore la compréhension", "afficher": True}
    ]
}

ordre_affichage = ["bloc_1", "bloc_2", "bloc_3"]

def afficher_blocs(dico, ordre, largeur_max):

    bordure_horizontale = "-" * largeur_max

    for cle_bloc in ordre:
        lignes = dico.get(cle_bloc, [])

        lignes_a_afficher = [ligne for ligne in lignes if ligne["afficher"]]

        if lignes_a_afficher:
            print(bordure_horizontale)

            for ligne in lignes_a_afficher:
                texte_min = ligne["texte"].lower()
                texte_formate = texte_min.rjust(largeur_max - 3)
                print(f"| {texte_formate}|")

            print(bordure_horizontale)

if __name__ == "__main__":
    afficher_blocs(dictionnaire_phrases, ordre_affichage, MAX_WIDTH)