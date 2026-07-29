from agents.trend_agent import TrendAgent
from agents.research_agent import ResearchAgent
from agents.script_writer_agent import ScriptWriterAgent
from services.script_service import ScriptService
from agents.fact_checker_agent import FactCheckerAgent
from agents.qa_agent import QAAgent
from agents.ai_storyboard_agent import AIStoryboardAgent
from services.storyboard_service import StoryboardService
from agents.ai_script_writer import AIScriptWriter
from agents.voice_agent import VoiceAgent
from agents.image_prompt_agent import ImagePromptAgent
from services.image_prompt_service import ImagePromptService
from services.metadata_service import MetadataService
from models.project import Project


"""
BNFAI Master Orchestrator
"""


class Orchestrator:

 def start(self):

    print("Starting BNFAI Factory...\n")

    trend_agent = TrendAgent()
    research_agent = ResearchAgent()
    fact_checker = FactCheckerAgent()
    script_writer = AIScriptWriter()
    qa_agent = QAAgent()
    script_service = ScriptService()
    storyboard_agent = AIStoryboardAgent()
    storyboard_service = StoryboardService()
    voice_agent = VoiceAgent()
    image_prompt_agent = ImagePromptAgent()
    image_prompt_service = ImagePromptService()

    metadata_service = MetadataService()


    topics = trend_agent.discover_topics()

    topic = topics[0]

    project = Project(topic=topic)

    print(f"Selected Topic: {project.topic}\n")

    project.research = research_agent.research(project.topic)

    result = fact_checker.verify(project.research)

    if not result["verified"]:
        print("❌ Fact verification failed.")
        print("Missing fields:")

        for field in result["missing"]:
            print(f"- {field}")

        return  

    project.script = script_writer.generate_script(project.research)

    qa_report = qa_agent.review(project.script)

    print("\n========== QA REPORT ==========")
    print(f"Score : {qa_report['score']}/100")
    print(f"Passed: {qa_report['passed']}")

    if qa_report["issues"]:
        print("\nIssues Found:")
        for issue in qa_report["issues"]:
            print(f"- {issue}")
    else:
        print("No issues found.")


    if qa_report["passed"]:
        project.script_file = script_service.save_script(
            project.topic,
            project.script
        )

        print(f"\n✅ Script saved to: {project.script_file}")
    else:
        print("\n❌ Script failed QA and was not saved.")

    project.storyboard = storyboard_agent.generate(
        project.research
    )

    project.storyboard_file = storyboard_service.save(
        project.topic,
        project.storyboard
    )

    print(f"\n✅ Storyboard saved to: {project.storyboard_file}")

    audio_files = voice_agent.generate(
        project.topic,
        project.storyboard
    )

    project.audio_folder = audio_files[0].parent

    print("\n✅ Audio files generated:")

    for audio in audio_files:
        print(audio)

    project.image_prompts = image_prompt_agent.generate(
        project.storyboard
    )

    project.image_prompt_file = image_prompt_service.save(
        project.topic,
        project.image_prompts
    )

    print(f"\n✅ Image prompts saved to: {project.image_prompt_file}")

    project.metadata_file = metadata_service.save(
        topic=project.topic,
        script_file=project.script_file,
        storyboard_file=project.storyboard_file,
        audio_folder=project.audio_folder,
        image_prompt_file=project.image_prompt_file,
    )

    print(f"\n✅ Metadata saved to: {project.metadata_file}")

    print(project.script)

    