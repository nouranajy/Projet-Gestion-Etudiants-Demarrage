import sqlite3

from etudiant import Etudiant


class DepotSQLite:
    """Dépôt SQLite pour les étudiants : CRUD + bilan."""

    def __init__(self, chemin=":memory:"):
        self.chemin = chemin
        self.con = sqlite3.connect(chemin)
        self.con.row_factory = sqlite3.Row
        self._creer_table()

    def _creer_table(self):
        self.con.execute("""
            CREATE TABLE IF NOT EXISTS etudiants (
                id   INTEGER PRIMARY KEY AUTOINCREMENT,
                nom  TEXT    NOT NULL UNIQUE,
                note REAL    NOT NULL CHECK (note BETWEEN 0 AND 20)
            )""")
        self.con.commit()

    # ---------- CREATE ----------
    def ajouter(self, etudiant: Etudiant) -> int:
        cur = self.con.execute(
            "INSERT INTO etudiants (nom, note) VALUES (?, ?)",
            (etudiant.nom, etudiant.note),
        )
        self.con.commit()
        etudiant.id = cur.lastrowid
        return etudiant.id

    # ---------- READ ----------
    def lister(self):
        rows = self.con.execute(
            "SELECT id, nom, note FROM etudiants ORDER BY id"
        )
        return [Etudiant(r["nom"], r["note"], r["id"]) for r in rows]

    def chercher(self, identifiant):
        # L'identifiant peut être un id (int) ou un nom (str)
        if isinstance(identifiant, int):
            r = self.con.execute(
                "SELECT id, nom, note FROM etudiants WHERE id = ?",
                (identifiant,),
            ).fetchone()
        else:
            r = self.con.execute(
                "SELECT id, nom, note FROM etudiants WHERE nom = ?",
                (identifiant,),
            ).fetchone()
        return Etudiant(r["nom"], r["note"], r["id"]) if r else None

    # ---------- UPDATE ----------
    def modifier_note(self, identifiant, note) -> bool:
        # Validation métier avant SQL
        Etudiant("tmp", note)  # lève ValueError si note invalide
        if isinstance(identifiant, int):
            cur = self.con.execute(
                "UPDATE etudiants SET note = ? WHERE id = ?",
                (float(note), identifiant),
            )
        else:
            cur = self.con.execute(
                "UPDATE etudiants SET note = ? WHERE nom = ?",
                (float(note), identifiant),
            )
        self.con.commit()
        return cur.rowcount > 0

    # ---------- DELETE ----------
    def supprimer(self, identifiant) -> bool:
        if isinstance(identifiant, int):
            cur = self.con.execute(
                "DELETE FROM etudiants WHERE id = ?", (identifiant,)
            )
        else:
            cur = self.con.execute(
                "DELETE FROM etudiants WHERE nom = ?", (identifiant,)
            )
        self.con.commit()
        return cur.rowcount > 0

    # ---------- BILAN ----------
    def bilan(self) -> dict:
        r = self.con.execute(
            "SELECT COUNT(*) AS total, AVG(note) AS moyenne, "
            "SUM(CASE WHEN note >= 10 THEN 1 ELSE 0 END) AS admis "
            "FROM etudiants"
        ).fetchone()
        total = r["total"]
        admis = r["admis"] or 0
        return {
            "total": total,
            "moyenne": round(r["moyenne"], 2) if total else None,
            "admis": admis,
            "taux_reussite": round(100 * admis / total, 1) if total else 0.0,
        }

    def fermer(self):
        self.con.close()