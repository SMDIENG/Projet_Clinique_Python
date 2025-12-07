from services.rendezvous_service import RendezVousService
from models.rendezvous import RendezVous
from utils.validator import demander_non_vide

def menu_rendezvous():
    while True:
        print("\n--- Gestion des rendez-vous ---")
        print("1. Ajouter un RDV")
        print("2. Lister les RDV")
        print("3. Retour")

        choix = input("Choix : ")

        if choix == "1":
            ajouter_rdv()
        elif choix == "2":
            lister_rdv()
        elif choix == "3":
            break
        else:
            print("Choix invalide")

def ajouter_rdv():
    patient_id = demander_non_vide("ID du patient : ")
    date_rdv = demander_non_vide("Date du RDV (YYYY-MM-DD HH:MM) : ")
    description = demander_non_vide("Description : ")

    rdv = RendezVous(None, patient_id, date_rdv, description)
    RendezVousService.ajouter(rdv)

    print("\nRDV enregistré.")

def lister_rdv():
    rdv = RendezVousService.lister()
    print("\nListe des RDV :")
    for r in rdv:
        print(" -", r)
