class ConfigurationError(Exception):
    """Erreur de base liée à la configuration."""


class MissingConfigError(ConfigurationError):
    """Levée lorsqu'une variable obligatoire est absente ou vide."""


class InvalidConfigTypeError(ConfigurationError):
    """Levée lorsqu'un champ n'a pas le type attendu."""


class InvalidConfigValueError(ConfigurationError):
    """Levée lorsqu'une valeur viole une règle métier (port, env, dossier)."""