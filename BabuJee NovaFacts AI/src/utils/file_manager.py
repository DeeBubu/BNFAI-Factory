"""
BNFAI File Manager
Creates and manages project folders.
"""

from pathlib import Path


class FileManager:

    def __init__(self):
        self.folders = [
            "assets",
            "outputs",
            "logs",
            "temp",
            "research",
            "scripts",
            "videos",
            "thumbnails"
        ]

    def create_project_folders(self):

        for folder in self.folders:
            Path(folder).mkdir(exist_ok=True)

        print("✅ Project folders are ready.")