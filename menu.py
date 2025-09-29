

def afficher_menu():
    print("\n=== MENU PRINCIPAL ===")
    print("1. Ajouter un produit")
    print("2. Supprimer un produit")
    print("3. Mettre à jour un produit")
    print("4. Afficher le stock")
    print("5. Statistiques du stock")
    print("6. Quitter")

def menu_interactif():
    while True:
        afficher_menu()
        choix = input("Entrez votre choix: ")
        
        if choix == "1":
            nom = input("Nom du produit: ")
            prix = float(input("Prix: "))
            quantite = int(input("Quantité: "))
            ajouter_produit(nom, prix, quantite)
            print(f"{nom} ajouté au stock.")
        
        elif choix == "2":
            nom = input("Nom du produit à supprimer: ")
            supprimer_produit(nom)
            print(f"{nom} supprimé du stock.")
        
        elif choix == "3":
            nom = input("Nom du produit à mettre à jour: ")
            prix = float(input("Nouveau prix: "))
            quantite = int(input("Nouvelle quantité: "))
            mettre_a_jour(nom, prix, quantite)
            print(f"{nom} mis à jour.")
        
        elif choix == "4":
            afficher_stock()
        
        elif choix == "5":
            print(f"Valeur totale du stock: {valeur_totale()}")
            print(f"Prix moyen: {prix_moyen()}")
            min_prod, max_prod = produit_min_max()
            print(f"Produit le moins cher: {min_prod}")
            print(f"Produit le plus cher: {max_prod}")
        
        elif choix == "6":
            print("Au revoir !")
            break
        
        else:
            print("Choix invalide. Veuillez réessayer.")
