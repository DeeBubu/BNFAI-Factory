"""
BNFAI Storyboard Agent
"""


class StoryboardAgent:

    def generate(self, research):

        scenes = [

            {
                "scene": 1,
                "title": "Hook",
                "visual": "Ice cube falling into a glass of water",
                "narration": f"Have you ever wondered... {research['title']}"
            },

            {
                "scene": 2,
                "title": "Explanation",
                "visual": "Animation showing water molecules freezing",
                "narration": research["definition"]
            },

            {
                "scene": 3,
                "title": "Key Facts",
                "visual": "Animated bullet points",
                "narration": " ".join(research["key_facts"])
            },

            {
                "scene": 4,
                "title": "Amazing Fact",
                "visual": "Frozen lake illustration",
                "narration": research["interesting_fact"]
            },

            {
                "scene": 5,
                "title": "Ending",
                "visual": "Subscribe animation",
                "narration": "Follow for more amazing science facts!"
            }

        ]

        return scenes