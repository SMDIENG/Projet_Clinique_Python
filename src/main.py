from utils.menu import menu_principal
from database.connection import get_connection

def tester_connexion():
    print("🔄 Test de connexion à la base de données...")
    conn = get_connection()
    if conn:
        print("✅ Connexion PostgreSQL réussie !")
        conn.close()
    else:
        print("❌ Impossible de se connecter à la base.")

if __name__ == "__main__":
    print("===== SYSTEME DE GESTION DE CLINIQUE =====")

    # Vérifier que la base est accessible
    tester_connexion()

    print("\nDémarrage du programme...")
    menu_principal()

