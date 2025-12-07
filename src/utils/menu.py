from controllers.auth_controller import *
from controllers.patient_controller import *
from controllers.rendezvous_controller import *

def menu_principal():
    print("===== CLINIQUE - SYSTEME DE GESTION =====")
    user = login()

    if not user:
        print("\nÉchec de connexion. Le programme s'arrête.")
        return

    while True:
        print("\n===== MENU =====")
        print("1. Gérer les patients")
        print("2. Gérer les rendez-vous")
        print("3. Déconnexion")
        choix = input("Votre choix : ")

        if choix == "1":
            menu_patients()
        elif choix == "2":
            menu_rendezvous()
        elif choix == "3":
            break
        else:
            print("Choix invalide")
