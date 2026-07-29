"""
BNFAI AI Image Prompt Agent
Generates professional AI image prompts from the storyboard.
"""

import json

from ollama import chat

from services.prompt_service import PromptService
from core.config import OLLAMA_MODEL


class ImagePromptAgent:

    def generate(self, storyboard):

        prompt_service = PromptService()

        system_prompt = prompt_service.load_prompt("image_prompt.txt")

        storyboard_json = json.dumps(storyboard, indent=2)

        prompt = f"""
{system_prompt}

Storyboard:

{storyboard_json}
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

        return json.loads(response["message"]["content"])