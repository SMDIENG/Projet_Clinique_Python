from services.auth_service import AuthService
from utils.validator import demander_non_vide

def login():
    print("\n=== Connexion ===")
    email = demander_non_vide("Email : ")
    password = demander_non_vide("Mot de passe : ")

    user = AuthService.login(email, password)

    if user:
        print(f"\nBienvenue {user['email']} ({user['role']}) !")

    return user
