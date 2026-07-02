-- Connectez-vous d'abord à votre serveur PostgreSQL et créez la base de données :
-- CREATE DATABASE ifri_mentorlink;

-- Script de création de la table (à exécuter dans la base ifri_mentorlink)
CREATE TABLE mentors (
    id SERIAL PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    matieres VARCHAR(255) NOT NULL, -- Exemple: "Maths, Python, Reseaux"
    heure_dispo INT NOT NULL,        -- Exemple: 14 (pour 14h00)
    filiere VARCHAR(100),
    format_mentorat VARCHAR(50)     -- "Présentiel", "En ligne" ou "Les deux"
);

-- Insertion des 3 mentors requis au minimum pour le test
INSERT INTO mentors (nom, matieres, heure_dispo, filiere, format_mentorat) VALUES
('Jean Dupont', 'Maths, Python, Algorithmique', 14, 'Sécurité Informatique', 'Les deux'),
('Marie Silva', 'Base de données, SQL, PHP', 10, 'Génie Logiciel', 'En ligne'),
('Arnaud Tossou', 'Python, Réseaux, Cybersécurité', 15, 'Sécurité Informatique', 'Présentiel');