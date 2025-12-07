# Projet Clinique - Python & PostgreSQL

Application Python permettant de gérer :
- les patients
- les utilisateurs (médecins, secrétaires)
- les rendez-vous

## Technologies
- Python 3
- PostgreSQL
- psycopg2
- bcrypt
- VS Code

## Installation

1. Cloner le dépôt :
git clone https://github.com/votre/projet-clinique.git

2. Installer les dépendances :
pip install -r requirements.txt

3. Configurer la base dans `.env`

4. Créer les tables :
python src/database/create_tables.py

5. Faire des insertions:
-- INSERTION UTILISATEUR PAR DÉFAUT
INSERT INTO utilisateur (
    matricule, nom, prenom, email, password, role
) VALUES (
    'UT001',
    'Admin',
    'Systeme',
    'admin@clinique.com',
    '$2b$12$tQz4yTrP5F91ZdZfjlaiZ.TE4Miuazpo0lLoQ.yVhOYrVnEPi6xOa',
    'secretaire'
);
INSERT INTO utilisateur (matricule, nom, prenom, email, password, role)
VALUES
('SEC001', 'Diop', 'Awa', 'awa.diop@clinique.com', '$2b$12$tQz4yTrP5F91ZdZfjlaiZ.TE4Miuazpo0lLoQ.yVhOYrVnEPi6xOa', 'secretaire'),
('SEC002', 'Diallo', 'Fatou', 'fatou.diallo@clinique.com', '$2b$12$tQz4yTrP5F91ZdZfjlaiZ.TE4Miuazpo0lLoQ.yVhOYrVnEPi6xOa', 'secretaire'),

('MED001', 'Faye', 'Mamadou', 'mamadou.faye@clinique.com', '$2b$12$tQz4yTrP5F91ZdZfjlaiZ.TE4Miuazpo0lLoQ.yVhOYrVnEPi6xOa', 'medecin'),
('MED002', 'Sarr', 'Adama', 'adama.sarr@clinique.com', '$2b$12$tQz4yTrP5F91ZdZfjlaiZ.TE4Miuazpo0lLoQ.yVhOYrVnEPi6xOa', 'medecin'),
('MED003', 'Ndour', 'Khady', 'khady.ndour@clinique.com', '$2b$12$tQz4yTrP5F91ZdZfjlaiZ.TE4Miuazpo0lLoQ.yVhOYrVnEPi6xOa', 'medecin');

INSERT INTO patient (matricule, nom, prenom, telephone, email, date_naissance, medecin_id)
VALUES
('PAT001', 'Ndiaye', 'Aliou', '771112233', 'aliou@gmail.com', '1990-04-12', 13),
('PAT002', 'Ba', 'Seynabou', '776667788', 'zeyna@gmail.com', '1985-09-30', 14),
('PAT003', 'Fall', 'Moustapha', '781234567', 'tapha@gmail.com', '2002-01-10', 15),
('PAT004', 'Gueye', 'Marie', '777654321', 'marie@gmail.com', '1998-03-22', 13),
('PAT005', 'Sy', 'Abdou', '775500660', 'abdou@gmail.com', '1976-07-05', 14);

select * from utilisateur;

UPDATE utilisateur
SET password = '$2b$12$JHusq7uH2k3tGx3CQmYvae0rC3WHc7yNYKTb9V0g4zQvGfKQ8R8le'
WHERE email = 'admin@clinique.com';

6. Lancer le programme :
python src/main.py
