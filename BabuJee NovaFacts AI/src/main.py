from utils.printer import line
from core.config import Config
from logging_system.logger import logger
from core.orchestrator import Orchestrator
from utils.file_manager import FileManager



"""
BabuJee NovaFacts AI
Main Entry Point
"""



def show_header(project_name):
    line()
    print(f"🚀 {project_name}")
    line()


def show_project_information():
    print(f"Project : {Config.PROJECT_NAME}")
    print(f"Version : {Config.VERSION}")
    print(f"Founder : {Config.FOUNDER}")
    print(f"Language: {Config.LANGUAGE}")

def show_future_goals():
    print("\nFuture Goals")
    print("-" * 20)

    print("1. Discover trending science topics")
    print("2. Verify scientific facts")
    print("3. Generate original scripts")
    print("4. Create AI videos")
    print("5. Upload to YouTube automatically")
    print("6. Analyse YouTube performance ")
    print("7. Learn and improve automatically")

def main():
    logger.info("Project Started")
    
    file_manager = FileManager()

    file_manager.create_project_folders()

    show_header(Config.PROJECT_NAME)

    show_project_information()

    factory = Orchestrator()

    factory.start()

    logger.success("BNFAI started successfully.")

    show_future_goals()

    line()


if __name__ == "__main__":
    main()

