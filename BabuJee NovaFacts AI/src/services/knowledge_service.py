"""
BNFAI Knowledge Service
Loads science knowledge from JSON files.
"""

import json
from pathlib import Path


class KnowledgeService:

    def __init__(self):
        self.base_path = Path("knowledge_base")

    def load_topic(self, topic):

        filename = (
            topic.lower()
                 .replace("?", "")
                 .replace(" ", "_")
        ) + ".json"

        # Search every category folder
        for category in self.base_path.iterdir():

            if category.is_dir():

                file_path = category / filename

                if file_path.exists():

                    with open(file_path, "r", encoding="utf-8") as file:
                        return json.load(file)

        return None