"""
BNFAI Quality Assurance Agent
"""


class QAAgent:

    def review(self, script):

        report = {
            "passed": True,
            "score": 100,
            "issues": []
        }

        if len(script) < 500:
            report["score"] -= 20
            report["issues"].append("Script is too short.")

        if "HOOK" not in script:
            report["score"] -= 30
            report["issues"].append("Hook section is missing.")

        if "ENDING" not in script:
            report["score"] -= 20
            report["issues"].append("Ending section is missing.")

        if report["score"] < 70:
            report["passed"] = False

        return report