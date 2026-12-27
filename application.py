from etudiant import Etudiant
from depot_sqlite import DepotSQLite

# --- Création du dépôt (base en mémoire pour la démonstration) ---
depot = DepotSQLite(":memory:")

# --- CREATE : ajout de plusieurs étudiants ---
depot.ajouter(Etudiant("Sara", 15))
depot.ajouter(Etudiant("Ali", 8))
depot.ajouter(Etudiant("Nora", 12))

# --- READ : lister ---
print("Liste des étudiants :")
for e in depot.lister():
    print(f"  {e} → admis : {e.admis}")

# --- READ : chercher par nom et par id ---
print("\nRecherche 'Ali'    :", depot.chercher("Ali"))
print("Recherche id=1     :", depot.chercher(1))
print("Recherche 'Inconnu':", depot.chercher("Inconnu"))

# --- UPDATE : modifier une note ---
print("\nModification note d'Ali (8 → 13) :", depot.modifier_note("Ali", 13))
print("Après modification :", depot.chercher("Ali"))

# Tentative de modification avec note invalide
try:
    depot.modifier_note("Ali", 25)
except ValueError as err:
    print("Erreur attrapée :", err)

# --- DELETE : supprimer un étudiant ---
print("\nSuppression de Nora :", depot.supprimer("Nora"))
print("Suppression 'Absent':", depot.supprimer("Absent"))

# --- BILAN ---
print("\nBilan final :", depot.bilan())

# --- Validation de l'entité ---
print("\nTest de validation de l'entité :")
try:
    Etudiant("Bob", 25)
except ValueError as err:
    print("Erreur attrapée :", err)

# --- Fermeture ---
depot.fermer()