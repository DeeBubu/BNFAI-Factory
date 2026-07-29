"""
BNFAI Research Agent
"""

from services.knowledge_service import KnowledgeService


class ResearchAgent:

    def __init__(self):
        self.knowledge_service = KnowledgeService()

    def research(self, topic):

        return self.knowledge_service.load_topic(topic)