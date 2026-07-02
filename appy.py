from flask import Flask, render_template, request
import psycopg2
from psycopg2.extras import RealDictCursor

app = Flask(__name__)

# Configuration de la connexion PostgreSQL
def get_db_connection():
    return psycopg2.connect(
        host="localhost",
        database="ifri_mentorlink 2",
        user="postgres",             # Votre nom d'utilisateur PostgreSQL (souvent 'postgres')
        password="loko" # Votre mot de passe PostgreSQL
    )

def calculer_matching(mentor, matieres_recherchees, heure_souhaitee, filiere_recherche):
    # 1. Vérification de la matière commune
    matieres_mentor = [m.strip().lower() for m in mentor['matieres'].split(',')]
    matieres_communes = [m for m in matieres_recherchees if m in matieres_mentor]
    
    if not matieres_communes:
        return None # Aucun point commun
    
    # 2. Vérification de la tolérance horaire (+/- 1 heure)
    if abs(mentor['heure_dispo'] - heure_souhaitee) > 1:
        return None # Hors créneau
    
    # 3. Calcul du Score de compatibilité simple
    score = len(matieres_communes) * 10 # 10 points par matière en commun
    if mentor['heure_dispo'] == heure_souhaitee:
        score += 10 # Bonus si l'heure est exacte
    else:
        score += 5  # Bonus réduit si c'est à +/- 1h
        
    if filiere_recherche and mentor['filiere'] and mentor['filiere'].lower() == filiere_recherche.lower():
        score += 10 # Bonus si la filière correspond
        
    return {
        'nom': mentor['nom'],
        'matieres_communes': ", ".join(matieres_communes).title(),
        'disponibilites': f"{mentor['heure_dispo']}h00",
        'format_mentorat': mentor['format_mentorat'],
        'score': score
    }

@app.route('/', methods=['GET', 'POST'])
def index():
    resultats = []
    recherche = {}
    
    if request.method == 'POST':
        # Récupération des données du formulaire unique
        matieres_input = request.form.get('matieres', '')
        heure_input = request.form.get('heure')
        filiere_input = request.form.get('filiere', '').strip()
        
        recherche = {'matieres': matieres_input, 'heure': heure_input, 'filiere': filiere_input}
        
        if matieres_input and heure_input:
            matieres_recherchees = [m.strip().lower() for m in matieres_input.split(',')]
            heure_souhaitee = int(heure_input)
            
            # Récupération des mentors depuis PostgreSQL
            conn = get_db_connection()
            # RealDictCursor permet de récupérer les lignes sous forme de dictionnaire clé:valeur
            cursor = conn.cursor(cursor_factory=RealDictCursor)
            cursor.execute("SELECT * FROM mentors;")
            tous_les_mentors = cursor.fetchall()
            cursor.close()
            conn.close()
            
            # Application de l'algorithme de matching
            for mentor in tous_les_mentors:
                match = calculer_matching(mentor, matieres_recherchees, heure_souhaitee, filiere_input)
                if match:
                    resultats.append(match)
            
            # Tri des résultats par score décroissant
            resultats = sorted(resultats, key=lambda x: x['score'], reverse=True)

    return render_template('index.html', resultats=resultats, recherche=recherche)

if __name__ == '__main__':
    app.run(debug=True)