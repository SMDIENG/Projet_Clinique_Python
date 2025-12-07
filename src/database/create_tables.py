from database.connection import get_connection

def create_tables():
    conn = get_connection()
    if conn is None:
        print("❌ Impossible de se connecter à la base.")
        return

    cur = conn.cursor()

    # TABLE UTILISATEUR
    cur.execute("""
        CREATE TABLE IF NOT EXISTS utilisateur (
            id SERIAL PRIMARY KEY,
            matricule VARCHAR(20) UNIQUE NOT NULL,
            nom VARCHAR(100) NOT NULL,
            prenom VARCHAR(100) NOT NULL,
            email VARCHAR(150) UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role VARCHAR(20) NOT NULL CHECK (role IN ('medecin', 'secretaire'))
        );
    """)

    # TABLE PATIENT
    cur.execute("""
        CREATE TABLE IF NOT EXISTS patient (
            id SERIAL PRIMARY KEY,
            matricule VARCHAR(20) UNIQUE NOT NULL,
            nom VARCHAR(100) NOT NULL,
            prenom VARCHAR(100) NOT NULL,
            telephone VARCHAR(20),
            email VARCHAR(150),
            date_naissance DATE,
            medecin_id INT REFERENCES utilisateur(id) ON DELETE SET NULL
        );
    """)

    # TABLE RENDEZVOUS
    cur.execute("""
        CREATE TABLE IF NOT EXISTS rendezvous (
            id SERIAL PRIMARY KEY,
            patient_id INT NOT NULL REFERENCES patient(id) ON DELETE CASCADE,
            date_rdv TIMESTAMP NOT NULL
        );
    """)

    # INSERTION UTILISATEUR PAR DÉFAUT
    cur.execute("""
        INSERT INTO utilisateur (
            matricule, nom, prenom, email, password, role
        ) VALUES (
            'UT001',
            'Admin',
            'Systeme',
            'admin@clinique.com',
            '$2b$12$tQz4yTrP5F91ZdZfjlaiZ.TE4Miuazpo0lLoQ.yVhOYrVnEPi6xOa'           'secretaire'
        )
        ON CONFLICT (email) DO NOTHING;
    """)

    conn.commit()
    cur.close()
    conn.close()

    print("✅ Tables créées avec succès !")


if __name__ == "__main__":
    create_tables()
