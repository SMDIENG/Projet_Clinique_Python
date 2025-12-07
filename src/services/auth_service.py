from database.connection import get_connection
from security.password_hash import verify_password

class AuthService:

    @staticmethod
    def login(email, password):
        conn = get_connection()
        if not conn:
            print("❌ Connexion à la base impossible.")
            return None

        cur = conn.cursor()

        cur.execute("""
            SELECT id, email, password, role 
            FROM utilisateur 
            WHERE email = %s
        """, (email,))

        user = cur.fetchone()

        cur.close()
        conn.close()

        if not user:
            print("❌ Email introuvable.")
            return None

        id, email_db, hashed_pw, role = user

        if verify_password(password, hashed_pw):
            return {"id": id, "email": email_db, "role": role}

        print("❌ Mot de passe incorrect.")
        return None
