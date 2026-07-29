from agents.ai_script_writer import AIScriptWriter

research = {
    "title": "Why does ice float on water?",
    "definition": "Ice floats because it is less dense than liquid water.",
    "key_facts": [
        "Water expands when it freezes.",
        "Hydrogen bonds create an open crystal structure.",
        "The crystal structure decreases density.",
        "Less dense substances float on denser substances."
    ],
    "interesting_fact": "If ice sank, lakes and oceans could freeze from the bottom upward."
}

writer = AIScriptWriter()

script = writer.generate(research)

print("\n================ AI GENERATED SCRIPT ================\n")
print(script)