from database.connection import get_connection
from models.rendezvous import RendezVous

class RendezVousService:

    @staticmethod
    def ajouter(rdv: RendezVous):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO rendezvous(patient_id, date_rdv, description)
            VALUES (%s, %s, %s)
        """, (rdv.patient_id, rdv.date_rdv, rdv.description))
        conn.commit()
        cur.close()
        conn.close()

    @staticmethod
    def lister():
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM rendezvous")
        rows = cur.fetchall()
        rdv = [RendezVous(*row) for row in rows]
        cur.close()
        conn.close()
        return rdv
