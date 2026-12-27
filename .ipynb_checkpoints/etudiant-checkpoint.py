class Etudiant:
    """Entité métier avec validation de la note."""

    def __init__(self, nom, note, id=None):
        if not nom or not str(nom).strip():
            raise ValueError("Le nom ne peut pas être vide.")
        self.id = id
        self.nom = str(nom).strip()
        self.note = note  # passe par le setter

    @property
    def note(self):
        return self._note

    @note.setter
    def note(self, valeur):
        if not isinstance(valeur, (int, float)) or not (0 <= valeur <= 20):
            raise ValueError("La note doit être un nombre entre 0 et 20.")
        self._note = float(valeur)

    @property
    def admis(self):
        return self.note >= 10

    def __repr__(self):
        return f"Etudiant(id={self.id}, nom={self.nom!r}, note={self.note})"