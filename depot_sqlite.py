import sqlite3

class DepotSQLite:
    def __init__(self, chemin):
        self.chemin = chemin
        # À compléter : créer la table etudiants si nécessaire.
        pass

    def ajouter(self, etudiant):
        # À compléter : INSERT avec paramètres (?, ?).
        pass

    def lister(self):
        # À compléter : SELECT ... ORDER BY id.
        pass

    def chercher(self, identifiant):
        # À compléter : SELECT ... WHERE id = ?.
        pass

    def modifier_note(self, identifiant, note):
        # À compléter : UPDATE ... WHERE id = ?.
        pass

    def supprimer(self, identifiant):
        # À compléter : DELETE ... WHERE id = ?.
        pass

    def bilan(self):
        # À compléter : COUNT(*), AVG(note) et nombre admis.
        pass
