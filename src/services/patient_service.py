from database.connection import get_connection
from models.patient import Patient

class PatientService:

    @staticmethod
    def ajouter(patient: Patient):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO patient(nom, prenom, telephone, adresse)
            VALUES (%s, %s, %s, %s)
        """, (patient.nom, patient.prenom, patient.telephone, patient.adresse))
        conn.commit()
        cur.close()
        conn.close()

    @staticmethod
    def lister():
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM patient")
        rows = cur.fetchall()
        patients = [Patient(*row) for row in rows]
        cur.close()
        conn.close()
        return patients
