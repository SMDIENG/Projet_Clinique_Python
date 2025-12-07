class RendezVous:
    def __init__(self, id=None, patient_id=None, date_rdv=None, description=""):
        self.id = id
        self.patient_id = patient_id
        self.date_rdv = date_rdv
        self.description = description

    def __repr__(self):
        return f"RDV {self.id} - Patient {self.patient_id} le {self.date_rdv}"