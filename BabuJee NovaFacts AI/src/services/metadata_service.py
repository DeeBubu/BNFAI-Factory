"""
BNFAI Metadata Service
Stores metadata for each generated project.
"""

import json
from pathlib import Path
from datetime import datetime


class MetadataService:

    def __init__(self):

        self.output_folder = Path("outputs/metadata")
        self.output_folder.mkdir(parents=True, exist_ok=True)

    def save(
        self,
        topic,
        script_file,
        storyboard_file,
        audio_folder,
        image_prompt_file,
    ):

        filename = (
            topic.lower()
                 .replace("?", "")
                 .replace(" ", "_")
        ) + ".json"

        file_path = self.output_folder / filename

        metadata = {

            "topic": topic,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "script_file": str(script_file),
            "storyboard_file": str(storyboard_file),
            "audio_folder": str(audio_folder),
            "image_prompt_file": str(image_prompt_file)

        }

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(metadata, file, indent=4)

        return file_path