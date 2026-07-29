"""
BNFAI Project Model
Stores all project information throughout the pipeline.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass
class Project:

    topic: str

    research: dict | None = None

    script: str | None = None
    storyboard: list | None = None

    script_file: Path | None = None
    storyboard_file: Path | None = None

    audio_folder: Path | None = None

    image_prompts: list | None = None
    image_prompt_file: Path | None = None

    metadata_file: Path | None = None