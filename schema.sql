CREATE TABLE mentors (
    id SERIAL PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    matieres VARCHAR(255) NOT NULL, 
    heure_dispo INT NOT NULL,        -- Exemple: 14 (pour 14h00)
    filiere VARCHAR(100),
    format_mentorat VARCHAR(50)     
);

--le test
INSERT INTO mentors (nom, matieres, heure_dispo, filiere, format_mentorat) VALUES
('Jean Dupont', 'Maths, Python, Algorithmique', 14, 'Suite et serie numérique', 'Les deux'),
('Marie Silva', 'Base de données, SQL, PHP', 10, 'Administration sous linux', 'En ligne'),
('Arnaud Tossou', 'Python, Anglais technique, projet integrateur', 15, 'Equation différentielle', 'Présentiel');