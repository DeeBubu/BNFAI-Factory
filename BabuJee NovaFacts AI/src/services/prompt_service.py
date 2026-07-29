"""
BNFAI Prompt Service
Loads AI prompts from text files.
"""

from pathlib import Path


class PromptService:

    def load_prompt(self, filename):

        prompts_folder = Path(__file__).parent.parent / "prompts"

        prompt_file = prompts_folder / filename

        with open(prompt_file, "r", encoding="utf-8") as file:
            return file.read()