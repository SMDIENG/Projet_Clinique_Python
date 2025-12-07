class Patient:
    def __init__(self, id=None, nom="", prenom="", telephone="", adresse=""):
        self.id = id
        self.nom = nom
        self.prenom = prenom
        self.telephone = telephone
        self.adresse = adresse

    def __repr__(self):
        return f"{self.id} - {self.nom} {self.prenom} ({self.telephone})"