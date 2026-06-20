import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.researcher import ResearchAgent
from agents.analyst import AnalysisAgent
from agents.critic import CriticAgent
from agents.reporter import ReporterAgent

class Orchestrator:
    def __init__(self):
        self.researcher = ResearchAgent()
        self.analyst = AnalysisAgent()
        self.critic = CriticAgent()
        self.reporter = ReporterAgent()

    def run_pipeline(self, competitors, output_dir="reports"):
        """
        Runs the end-to-end multi-agent pipeline for a list of competitors.
        """
        print(f"[Orchestrator] Starting intelligence gathering for: {competitors}")
        
        all_raw_findings = []
        # Phase 1: Research
        for competitor in competitors:
            if not competitor.strip():
                continue
            findings = self.researcher.run(competitor.strip())
            all_raw_findings.extend(findings)
            
        if not all_raw_findings:
            print("[Orchestrator] No research findings discovered.")
            return {
                "success": False,
                "error": "No updates or sources discovered for the specified competitors.",
                "results": []
            }
            
        # Phase 2: Analysis
        analyzed_results = self.analyst.run(all_raw_findings)
        
        # Phase 3: Critic Validation
        validated_results = self.critic.run(analyzed_results)
        
        # Phase 4: Report Generation
        filepath, filename, content = self.reporter.run(validated_results, output_dir=output_dir)
        
        return {
            "success": True,
            "filepath": filepath,
            "filename": filename,
            "markdown": content,
            "results": validated_results
        }

if __name__ == "__main__":
    # Local dry-run test
    orchestrator = Orchestrator()
    res = orchestrator.run_pipeline(["OpenAI", "Anthropic"])
    print(f"Pipeline status: {res['success']}")
    if res['success']:
        print(f"Report written to: {res['filepath']}")
