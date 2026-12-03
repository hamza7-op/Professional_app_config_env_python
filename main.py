import os

from config import *
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent / '.env'
load_dotenv(env_path)

def load_configuration() -> Configuration:

    app_name = get_required_str('APP_NAME')
    app_version = get_required_str('APP_VERSION')
    app_env = get_required_str('APP_ENV')
    app_debug = get_env_bool('APP_DEBUG', False)
    app_port = get_env_int('APP_PORT', 8080)

    database_host = get_required_str('DATABASE_HOST')
    database_port = get_env_int('DATABASE_PORT', 3306)
    database_name = get_required_str('DATABASE_NAME')
    database_user = get_required_str('DATABASE_USER')
    database_password = get_required_str('DATABASE_PASSWORD')

    data_dir = Path(get_required_str('DATA_DIR'))
    reports_dir = Path(get_required_str('REPORTS_DIR'))
    logs_dir = Path(get_required_str('LOGS_DIR'))

    config = Configuration(
        app_name=app_name,
        app_version=app_version,
        app_env=app_env,
        debug=app_debug,
        port=app_port,
        database_host=database_host,
        database_port=database_port,
        database_name=database_name,
        database_user=database_user,
        database_password=database_password,
        data_dir=data_dir,
        reports_dir=reports_dir,
        logs_dir=logs_dir
    )

    return config


print(load_configuration())















