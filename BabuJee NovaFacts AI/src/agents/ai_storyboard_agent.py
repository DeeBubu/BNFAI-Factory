"""
BNFAI AI Storyboard Agent

Generates dynamic educational video storyboards
using local AI model.
"""

import json
from ollama import chat

from services.prompt_service import PromptService
from core.config import OLLAMA_MODEL


class AIStoryboardAgent:

    def __init__(self):
        self.prompt_service = PromptService()


    def generate(self, research):

        system_prompt = self.prompt_service.load_prompt(
            "storyboard.txt"
        )

        prompt = f"""
{system_prompt}


TOPIC:
{research["title"]}


DEFINITION:
{research["definition"]}


KEY FACTS:
{chr(10).join(research["key_facts"])}


INTERESTING FACT:
{research["interesting_fact"]}
"""


        response = chat(
            model=OLLAMA_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )


        content = response["message"]["content"]


        return json.loads(content)