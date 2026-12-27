<div align="center">

<!-- University Information with Large Fonts -->
<h1>Faculty of Sciences - Kénitra</h1>
<h2>Ibn Tofail University</h2>

<br/>

<h3>LUS Génie Logiciel : Langage de programmation Python | 2026/2027</h3>
<p>
  <b>Student:</b> Noura Najy &nbsp;|&nbsp; <b>Encadrant:</b> Pr. RGUIG Bouchra
</p>

<br/>
<hr style="width: 50%; border: 1px solid #ccc;" />
<br/>

<h1>🎓 Student Management Project</h1>
<p><b>A clean, object-oriented Python application for student management backed by SQLite.</b></p>

[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Jupyter](https://img.shields.io/badge/JupyterLab-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](https://jupyter.org/)
[![unittest](https://img.shields.io/badge/unittest-Built--in-4B8BBE?style=for-the-badge&logo=python&logoColor=white)](https://docs.python.org/3/library/unittest.html)

</div>

---

## 📖 About The Project

This project is a complete Python application illustrating **advanced object-oriented programming**, **SQLite persistence**, and **unit testing**. It was developed as the final deliverable of **Séance 8** of the Python module.

The project is organized around three layers:

*   **`etudiant.py`** — the business entity with validation (property / setter).
*   **`depot_sqlite.py`** — the persistence layer (SQLite CRUD + bilan).
*   **`application.py`** — the orchestration script with a full scenario.

### ✨ Key Features

*   **🔐 Encapsulation**: The `note` attribute is protected by a `@property` / `@note.setter` pair that enforces the range **[0, 20]** and raises `ValueError` on invalid input.
*   **📊 Computed Property**: `admis` returns `True` when `note >= 10`, without storing anything.
*   **🧱 Strong Validation**: Empty names are rejected, non-numeric notes are rejected, and the SQLite table adds a `CHECK (note BETWEEN 0 AND 20)` constraint as defense-in-depth.
*   **💾 CRUD Repository**: `ajouter`, `lister`, `chercher`, `modifier_note`, `supprimer` — all using **parameterized SQL** (`?`) to prevent injection.
*   **📈 Bilan**: `COUNT(*)`, `AVG(note)` and admitted count computed in a single SQL query.
*   **🧪 Unit Tests**: 7 tests using `unittest` (validation, CRUD, bilan) — all green.
*   **📓 Notebook**: `TP08_NOURA_NAJY.ipynb` contains Exercises 39 to 48 fully executed with outputs.

---

## 🛠️ Technology Stack

<div align="center">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" height="50" alt="Python" title="Python 3.14" />
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/sqlite/sqlite-original.svg" height="50" alt="SQLite" title="SQLite 3" style="margin-left: 20px;" />
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/jupyter/jupyter-original.svg" height="50" alt="Jupyter" title="JupyterLab" style="margin-left: 20px;" />
</div>

<br>

*   **Language:** Python 3.10+ (tested on Python 3.14)
*   **Database:** SQLite 3 (built-in `sqlite3`)
*   **Notebook:** JupyterLab
*   **Testing:** `unittest` (standard library)
*   **Dependencies:** **none** — no `pip install` required

---

## 📂 Project Structure

```text
Projet_Gestion_Etudiants_Demarrage/
├── etudiant.py            # Entity Etudiant (nom, note, admis)
├── depot_sqlite.py        # DepotSQLite (CRUD + bilan)
├── application.py         # Orchestration script (scenario)
├── TP08_NOURA_NAJY.ipynb  # Exercises 39 to 48, executed
├── README.md              # This file
└── README.txt             # Plain-text version (submission)
