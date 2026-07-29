"""
BNFAI Storyboard Service
Saves storyboard as JSON.
"""

import json
from pathlib import Path


class StoryboardService:

    def __init__(self):
        self.output_folder = Path("outputs/storyboards")
        self.output_folder.mkdir(parents=True, exist_ok=True)

    def save(self, topic, storyboard):

        filename = (
            topic.lower()
                 .replace("?", "")
                 .replace(" ", "_")
        ) + ".json"

        file_path = self.output_folder / filename

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(storyboard, file, indent=4)

        return file_path