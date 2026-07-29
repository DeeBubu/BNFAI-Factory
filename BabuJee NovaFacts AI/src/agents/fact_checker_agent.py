"""
BNFAI Fact Checker Agent
"""


class FactCheckerAgent:

    def verify(self, research):

        required_fields = [
            "title",
            "definition",
            "key_facts",
            "interesting_fact",
            "references"
        ]

        missing_fields = []

        for field in required_fields:
            if field not in research:
                missing_fields.append(field)

        if missing_fields:
            return {
                "verified": False,
                "missing": missing_fields
            }

        return {
            "verified": True,
            "missing": []
        }