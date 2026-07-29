"""
Configuration Manager
Loads project settings from the .env file.
"""

import os

from dotenv import load_dotenv

OLLAMA_MODEL = "qwen2.5:3b"

load_dotenv()


class Config:
    PROJECT_NAME = os.getenv("PROJECT_NAME")
    VERSION = os.getenv("VERSION")
    FOUNDER = os.getenv("FOUNDER")
    LANGUAGE = os.getenv("LANGUAGE")
