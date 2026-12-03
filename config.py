import os
from dataclasses import dataclass, field
from pathlib import  Path
from exceptions import (
    ConfigurationError,
    InvalidConfigTypeError,
    InvalidConfigValueError,
    MissingConfigError
)


@dataclass(frozen=True)
class Configuration:

    app_name: str
    app_version: str
    app_env: str
    debug: bool
    port: int

    database_host: str
    database_port: int
    database_name: str
    database_user: str
    database_password: str = field(repr=False)

    data_dir: Path
    reports_dir: Path
    logs_dir: Path


    def __post_init__(self):

        required_strings = {
            "app_name": self.app_name,
            "app_version": self.app_version,
            "app_env": self.app_env,
            "database_host": self.database_host,
            "database_name": self.database_name,
            "database_user": self.database_user,
        }

        for key, value in required_strings.items():
            if not isinstance(value, str):
                raise InvalidConfigTypeError(f"la variable {key} doit etre in string !")

            if not value.strip():
                raise MissingConfigError(f"la variable {key} est obligatoire !")


        ALLOWED_ENVIRONMENTS = {
            "development",
            "testing",
            "production"
        }

        if self.app_env not in ALLOWED_ENVIRONMENTS:
            raise MissingConfigError(f"app_env invalide ! Attendue : {ALLOWED_ENVIRONMENTS}")



        if not isinstance(self.debug, bool):
            raise InvalidConfigTypeError("La valeur de debug doit etre un boolean !")

        if self.app_env == 'production':
            if self.debug:
                raise InvalidConfigValueError("Le debug ne peut etre True en production !")

        if type(self.port) is not int or type(self.database_port) is not int:
            raise InvalidConfigTypeError("Le numero de port doit etre numerique !")

        if not 1 <= self.port <= 65535 or not 1 <= self.database_port <= 65535:
            raise InvalidConfigValueError("Le numero de port doit etre entre 1 et 65535 !")

        if not isinstance(self.database_password, str):
            raise InvalidConfigTypeError("Le mot de passe de la base de donnees doit etre sous forme string !")

        if not self.database_password.strip():
            raise MissingConfigError("Le mot de passe de la base de donnees est obligatoire !")


        path_dicts = {
            "data_dir" : self.data_dir,
            "reports_dir" : self.reports_dir,
            "logs_dir" : self.logs_dir
        }

        for key, value in path_dicts.items():
            if not isinstance(value, Path):
                raise InvalidConfigTypeError("Le chemin de dossier doit etre un Path !")

            if not str(value).strip():
                raise InvalidConfigValueError("Le nom dossier ou directory est invalide !")


    def create_dirs(self) -> None:
        parent_path = Path(__file__).resolve().parent

        os.makedirs(parent_path / self.data_dir, exist_ok=True)
        os.makedirs(parent_path / self.logs_dir, exist_ok=True)
        os.makedirs(parent_path / self.reports_dir, exist_ok=True)


    def __str__(self) -> str:
        return (
            f"=== {self.app_name} v{self.app_version} ===\n"
            f"[Application]\n"
            f"  Environnement : {self.app_env}\n"
            f"  Debug         : {self.debug}\n"
            f"  Port          : {self.port}\n"
            f"[Base de données]\n"
            f"  Hôte          : {self.database_host}:{self.database_port}\n"
            f"  Base          : {self.database_name}\n"
            f"  Utilisateur   : {self.database_user}\n"
            f"  Mot de passe  : {'********' if self.database_password else '(vide)'}\n"
            f"[Répertoires]\n"
            f"  Données       : {self.data_dir}\n"
            f"  Rapports      : {self.reports_dir}\n"
            f"  Logs          : {self.logs_dir}"
        )



def get_required_str(key: str) -> str:

    if not isinstance(key, str):
        raise TypeError("La clee doit etre un string")

    if not key.strip():
        raise ValueError("La clee est vide ! Clee obligatoire !")

    env = os.getenv(key)

    if env is None:
        raise ConfigurationError("Aucune valeur clee !")

    clean_env = env.strip()

    if not clean_env:
        raise ConfigurationError("La valeur du clee est obligatoire !")

    return clean_env



def get_env_int(
    key: str,
    default: int | None = None
) -> int:

    if not isinstance(key, str):
        raise TypeError("La clee doit etre un string")

    if not key.strip():
        raise ValueError("La clee est vide ! Clee obligatoire !")

    env = os.getenv(key)

    if env is None or not env.strip():
        if default is None:
            raise ConfigurationError(f"La variable environment {key} est obligatoire !")

        return default

    try:
        int_env = int(env.strip())

    except ValueError:
        raise ConfigurationError(f"La valeur du clee {key} doit etre un nombre entier !")


    return int_env



def get_env_bool(
    key: str,
    default: bool | None = None
) -> bool:

    if not isinstance(key, str):
        raise TypeError("La clee doit etre un string")

    if not key.strip():
        raise ValueError("La clee est vide ! Clee obligatoire !")

    env = os.getenv(key)

    if env is None or not env.strip():
        if default is not None and type(default) is not bool:
            raise TypeError("default doit être un booléen ou None.")

        if default is None:
            raise ConfigurationError(
                f"La variable d'environnement {key} est obligatoire."
            )

        return default


    bool_env = env.strip().lower()

    if bool_env in ('true', '1', 'yes', 'on'):
        return True

    if bool_env in ('false', '0', 'no', 'off'):
        return False

    else:
        raise ConfigurationError(f"La valeur obtenue n'est pas de sous type bool -> {bool_env}")



def validate_port(port: int) -> None:

    if type(port) is not int:
        raise TypeError("Le numero de port doit etre un entier !")

    if not 1 <= port <= 65535:
        raise ConfigurationError("Le numero de port doit etre entre 1 et 65535 !")






























