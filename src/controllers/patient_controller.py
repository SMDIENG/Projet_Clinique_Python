from services.patient_service import PatientService
from models.patient import Patient
from utils.validator import demander_non_vide

def menu_patients():
    while True:
        print("\n--- Gestion des patients ---")
        print("1. Ajouter un patient")
        print("2. Lister les patients")
        print("3. Retour")

        choix = input("Choix : ")

        if choix == "1":
            ajouter_patient()
        elif choix == "2":
            lister_patients()
        elif choix == "3":
            break
        else:
            print("Choix invalide")

def ajouter_patient():
    nom = demander_non_vide("Nom : ")
    prenom = demander_non_vide("Prénom : ")
    telephone = demander_non_vide("Téléphone : ")
    adresse = demander_non_vide("Adresse : ")

    p = Patient(None, nom, prenom, telephone, adresse)
    PatientService.ajouter(p)

    print("\nPatient ajouté avec succès.")

def lister_patients():
    patients = PatientService.lister()
    print("\nListe des patients :")
    for p in patients:
        print(" -", p)
