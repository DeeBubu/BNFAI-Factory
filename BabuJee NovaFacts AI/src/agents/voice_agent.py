"""
BNFAI Voice Agent
Generates narration audio from storyboard scenes.
"""

from pathlib import Path
import pyttsx3


class VoiceAgent:

    def __init__(self):
        self.engine = pyttsx3.init()

        # Speaking speed
        self.engine.setProperty("rate", 170)

        # Volume (0.0 to 1.0)
        self.engine.setProperty("volume", 1.0)

        self.base_output_folder = Path("outputs/audios")
        self.base_output_folder.mkdir(parents=True, exist_ok=True)

    def generate(self, topic, storyboard):

        topic_folder = (
            self.base_output_folder /
            topic.lower().replace("?", "").replace(" ", "_")
        )

        topic_folder.mkdir(parents=True, exist_ok=True)

        audio_files = []

        for scene in storyboard:

            filename = f"scene_{scene['scene']:02d}.mp3"
            filepath = topic_folder / filename

            self.engine.save_to_file(
                scene["narration"],
                str(filepath)
            )

            audio_files.append(filepath)

        self.engine.runAndWait()

        return audio_files