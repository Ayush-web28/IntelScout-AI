import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.orchestrator import Orchestrator

def main():
    print("=== Testing IntelScout AI Agents Pipeline ===")
    orchestrator = Orchestrator()
    
    # Run pipeline on a simple competitor query
    competitors = ["OpenAI"]
    print(f"Triggering execution run for: {competitors}")
    
    result = orchestrator.run_pipeline(competitors)
    print("\n--- Pipeline Execution Result Summary ---")
    print(f"Success Status: {result.get('success')}")
    
    if result.get("success"):
        print(f"Report File Generated: {result.get('filepath')}")
        print(f"Report Filename: {result.get('filename')}")
        print(f"Total Gathered Findings: {len(result.get('results', []))}")
        
        for idx, res in enumerate(result.get('results', [])):
            print(f"\n[{idx+1}] Title: {res.get('title')}")
            print(f"    Competitor: {res.get('competitor')}")
            print(f"    Category: {res.get('category')}")
            print(f"    Strategic Impact: {res.get('impact')}")
            print(f"    Guardrails Validated: {res.get('validated')}")
            print(f"    Audit Remarks: {res.get('reason')}")
    else:
        print(f"Pipeline execution failed: {result.get('error')}")

if __name__ == "__main__":
    main()
