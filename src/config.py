# Configuration settings for the Flask application

import os
from dotenv import load_dotenv

# Load biến môi trường từ file .env
load_dotenv()

class Config:
    """Base configuration."""
    SECRET_KEY = os.getenv('SECRET_KEY', 'a_default_secret_key')
    DEBUG = os.getenv('DEBUG', 'False').lower() in ['true', '1']
    TESTING = os.getenv('TESTING', 'False').lower() in ['true', '1']

    # DATABASE_URI sẽ lấy từ .env
    # Ví dụ PostgreSQL:
    # postgresql+psycopg2://postgres:1234@127.0.0.1:5433/s2o_db
    DATABASE_URI = os.getenv('DATABASE_URI')

    if not DATABASE_URI:
        raise ValueError("DATABASE_URI is not set in .env")

    CORS_HEADERS = 'Content-Type'


class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True


class TestingConfig(Config):
    """Testing configuration."""
    TESTING = True


class ProductionConfig(Config):
    """Production configuration."""
    pass


# =========================
# Swagger configuration
# =========================

class SwaggerConfig:
    """Swagger configuration."""
    template = {
        "swagger": "2.0",
        "info": {
            "title": "Todo API",
            "description": "API for managing todos",
            "version": "1.0.0"
        },
        "basePath": "/",
        "schemes": ["http", "https"],
        "consumes": ["application/json"],
        "produces": ["application/json"]
    }

    swagger_config = {
        "headers": [],
        "specs": [
            {
                "endpoint": 'apispec',
                "route": '/apispec.json',
                "rule_filter": lambda rule: True,
                "model_filter": lambda tag: True,
            }
        ],
        "static_url_path": "/flasgger_static",
        "swagger_ui": True,
        "specs_route": "/docs"
    }









# # Configuration settings for the Flask application

# import os

# class Config:
#     """Base configuration."""
#     SECRET_KEY = os.environ.get('SECRET_KEY') or 'a_default_secret_key'
#     DEBUG = os.environ.get('DEBUG', 'False').lower() in ['true', '1']
#     TESTING = os.environ.get('TESTING', 'False').lower() in ['true', '1']
#     DATABASE_URI = os.environ.get('DATABASE_URI') or 'mssql+pymssql://sa:Aa%40123456@127.0.0.1:1433/FlaskApiDB'
#     CORS_HEADERS = 'Content-Type'

# class DevelopmentConfig(Config):
#     """Development configuration."""
#     DEBUG = True
#     DATABASE_URI = os.environ.get('DATABASE_URI') or 'mssql+pymssql://sa:Aa%40123456@127.0.0.1:1433/FlaskApiDB'


# class TestingConfig(Config):
#     """Testing configuration."""
#     TESTING = True
#     DATABASE_URI = os.environ.get('DATABASE_URI') or 'mssql+pymssql://sa:Aa%40123456@127.0.0.1:1433/FlaskApiDB'


# class ProductionConfig(Config):
#     """Production configuration."""
#     DATABASE_URI = os.environ.get('DATABASE_URI') or 'mssql+pymssql://sa:Aa%40123456@127.0.0.1:1433/FlaskApiDB'

    
# template = {
#     "swagger": "2.0",
#     "info": {
#         "title": "Todo API",
#         "description": "API for managing todos",
#         "version": "1.0.0"
#     },
#     "basePath": "/",
#     "schemes": [
#         "http",
#         "https"
#     ],
#     "consumes": [
#         "application/json"
#     ],
#     "produces": [
#         "application/json"
#     ]
# }
# class SwaggerConfig:
#     """Swagger configuration."""
#     template = {
#         "swagger": "2.0",
#         "info": {
#             "title": "Todo API",
#             "description": "API for managing todos",
#             "version": "1.0.0"
#         },
#         "basePath": "/",
#         "schemes": [
#             "http",
#             "https"
#         ],
#         "consumes": [
#             "application/json"
#         ],
#         "produces": [
#             "application/json"
#         ]
#     }

#     swagger_config = {
#         "headers": [],
#         "specs": [
#             {
#                 "endpoint": 'apispec',
#                 "route": '/apispec.json',
#                 "rule_filter": lambda rule: True,
#                 "model_filter": lambda tag: True,
#             }
#         ],
#         "static_url_path": "/flasgger_static",
#         "swagger_ui": True,
#         "specs_route": "/docs"
#     }