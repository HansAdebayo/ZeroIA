data = [
    {"ville": "Paris", "montant": 200, "produit": "A"},
    {"ville": "Lyon", "montant": 150, "produit": "B"},
    {"ville": "Paris", "montant": 50, "produit": "C"},
    {"ville": "Marseille", "montant": 300, "produit": "A"},
    {"ville": "Lyon", "montant": 100, "produit": "A"},
    {"ville": "Paris", "montant": 120, "produit": "B"},
    {"ville": "Marseille", "montant": 50, "produit": "C"}
]
# VOTRE MISSION :
# Produire un dictionnaire de résultat qui ressemble à :
# {'Paris': 370, 'Lyon': 250, 'Marseille': 350}
montants_par_ville = {}
for entry in data:
    ville=entry['ville']
    montant=entry['montant']
    #print(ville,montant)
    if ville in montants_par_ville:
        montants_par_ville[ville]+=montant
    else:
        montants_par_ville[ville]=montant
print(montants_par_ville)


