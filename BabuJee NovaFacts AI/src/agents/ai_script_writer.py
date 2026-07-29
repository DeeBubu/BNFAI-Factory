"""
BNFAI AI Script Writer
Uses Ollama to generate professional educational scripts.
"""

from ollama import chat
from services.prompt_service import PromptService


class AIScriptWriter:

    def generate_script(self, research):

        prompt_service = PromptService()

        system_prompt = prompt_service.load_prompt("script_writer.txt")

        prompt = f"""
{system_prompt}

Topic:
{research["title"]}

Definition:
{research["definition"]}

Key Facts:
{chr(10).join(research["key_facts"])}

Interesting Fact:
{research["interesting_fact"]}
"""

        response = chat(
            model="qwen2.5:3b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]