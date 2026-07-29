"""
BNFAI Script Service
Saves generated scripts.
"""

from pathlib import Path


class ScriptService:

    def __init__(self):
        self.output_folder = Path("outputs/scripts")
        self.output_folder.mkdir(parents=True, exist_ok=True)

    def save_script(self, topic, script):

        filename = (
            topic.lower()
                 .replace("?", "")
                 .replace(" ", "_")
        ) + ".txt"

        file_path = self.output_folder / filename

        with open(file_path, "w", encoding="utf-8") as file:
            file.write(script)

        return file_path