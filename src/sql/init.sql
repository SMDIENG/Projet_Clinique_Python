-- ===========================================
--        CREATION DES TABLES DE LA CLINIQUE
-- ===========================================

-- TABLE UTILISATEUR (médecins + secrétaires)
CREATE TABLE IF NOT EXISTS utilisateur (
    id SERIAL PRIMARY KEY,
    matricule VARCHAR(20) UNIQUE NOT NULL,
    nom VARCHAR(100) NOT NULL,
    prenom VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role VARCHAR(20) NOT NULL CHECK (role IN ('medecin', 'secretaire'))
);

-- TABLE PATIENT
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

-- TABLE RENDEZ-VOUS
CREATE TABLE IF NOT EXISTS rendezvous (
    id SERIAL PRIMARY KEY,
    patient_id INT NOT NULL REFERENCES patient(id) ON DELETE CASCADE,
    date_rdv TIMESTAMP NOT NULL
);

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

