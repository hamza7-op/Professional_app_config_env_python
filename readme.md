# ⚙️ Professional Config Manager (`professional_config`)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Architecture](https://img.shields.io/badge/Architecture-Dataclass%20%26%20Typed-success)
![Security](https://img.shields.io/badge/Secrets-.env%20Protected-orange)

Un module de gestion et de validation stricte des configurations applicatives en Python. Il charge les variables d'environnement depuis un fichier `.env`, convertit et contrôle rigoureusement les types (`str`, `int`, `bool`, `Path`), applique des règles métier (plages de ports, environnements autorisés, existence des répertoires) et protège les données sensibles lors de l'affichage.

---

## ✨ Fonctionnalités clés

* **Chargement sécurisé :** Lecture des variables d'environnement via `python-dotenv` avec gestion des valeurs obligatoires et par défaut.
* **Typage fort & Immuabilité :** Modélisation centralisée dans une `@dataclass(frozen=True)` empêchant toute modification accidentelle de la configuration à l'exécution.
* **Validation stricte (`__post_init__`) :**
  * Vérification de présence et de non-vacuité des chaînes de caractères.
  * Conversion booléenne sécurisée (`"true"`, `"1"`, `"yes"`, `"on"`).
  * Contrôle strict des ports réseau TCP (`1` à `65535`, avec exclusion des booléens).
  * Validation et résolution des chemins système (`pathlib.Path`).
* **Gestion d'erreurs dédiée :** Hiérarchie d'exceptions personnalisées (`exceptions.py`) pour diagnostiquer immédiatement toute variable manquante ou invalide.
* **Protection des secrets :** Masquage automatique du mot de passe (`database_password`) dans `__repr__` (`field(repr=False)`) et dans l'affichage formaté `__str__`.

---

## 📁 Structure du projet

```text
professional_config/
├── .venv/               # Environnement virtuel Python (ignoré par Git)
├── .env                 # Variables d'environnement locales et secrets (ignoré par Git)
├── .env.example         # Modèle de configuration versionné
├── .gitignore           # Règles d'exclusion Git (.venv, .env, __pycache__)
├── requirements.txt     # Dépendances du projet (python-dotenv)
├── config.py            # Modèle AppConfig, parsers et logique de validation
├── exceptions.py        # Exceptions personnalisées de configuration
└── main.py              # Point d'entrée et démonstration du chargement