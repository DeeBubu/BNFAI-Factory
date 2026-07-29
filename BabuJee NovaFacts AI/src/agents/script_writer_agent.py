"""
BNFAI Script Writer Agent
"""


class ScriptWriterAgent:

    def generate_script(self, research):

        script = f"""
============================================================
🎬 TITLE
============================================================

{research["title"]}

============================================================
🎯 HOOK
============================================================

Have you ever wondered...

{research["title"]}

Let's discover the science behind it!

============================================================
📖 INTRODUCTION
============================================================

{research["definition"]}

============================================================
🔬 KEY FACTS
============================================================
"""

        for fact in research["key_facts"]:
            script += f"\n• {fact}"

        script += f"""

============================================================
🤯 AMAZING FACT
============================================================

{research["interesting_fact"]}

============================================================
📢 ENDING
============================================================

If you enjoyed this science fact,
don't forget to subscribe for more!

"""

        return script