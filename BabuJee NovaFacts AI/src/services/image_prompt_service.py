"""
BNFAI Image Prompt Service
Saves AI image prompts as JSON.
"""

import json
from pathlib import Path


class ImagePromptService:

    def __init__(self):

        self.output_folder = Path("outputs/image_prompts")
        self.output_folder.mkdir(parents=True, exist_ok=True)

    def save(self, topic, image_prompts):

        filename = (
            topic.lower()
                 .replace("?", "")
                 .replace(" ", "_")
        ) + ".json"

        file_path = self.output_folder / filename

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(image_prompts, file, indent=4)

        return file_path