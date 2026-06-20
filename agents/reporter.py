import os
from datetime import datetime

class ReporterAgent:
    def __init__(self):
        pass

    def run(self, validated_results, output_dir="reports"):
        """
        Compiles validated intelligence results into a Markdown report and writes it to a file.
        """
        print(f"[Reporter] Formatting intelligence reports for {len(validated_results)} items...")
        
        # Create output directory
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"competitor_intel_{timestamp}.md"
        filepath = os.path.join(output_dir, filename)
        
        # Write Markdown content
        markdown_lines = []
        markdown_lines.append(f"# Competitor Market Intelligence Report")
        markdown_lines.append(f"*Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*")
        markdown_lines.append(f"\n---\n")
        
        # Add Summary metrics
        total_items = len(validated_results)
        passed_items = sum(1 for r in validated_results if r.get("validated", False))
        failed_items = total_items - passed_items
        
        markdown_lines.append(f"## Executive Dashboard Summary")
        markdown_lines.append(f"- **Total Updates Scanned**: {total_items}")
        markdown_lines.append(f"- **Passed Quality Verification**: {passed_items}")
        markdown_lines.append(f"- **Flagged / Rejected**: {failed_items}")
        markdown_lines.append(f"\n---\n")
        
        # Add detailed updates
        markdown_lines.append(f"## Intelligence Details")
        
        for idx, result in enumerate(validated_results):
            status_symbol = "✅" if result.get("validated", False) else "❌"
            markdown_lines.append(f"### {idx+1}. {result.get('title')} {status_symbol}")
            markdown_lines.append(f"- **Competitor**: {result.get('competitor')}")
            markdown_lines.append(f"- **Category**: `{result.get('category')}`")
            markdown_lines.append(f"- **Strategic Impact**: **{result.get('impact')}**")
            markdown_lines.append(f"- **Source Link**: [{result.get('competitor')} Update Source]({result.get('url')})")
            
            if result.get("validated", False):
                markdown_lines.append(f"\n#### Summary\n{result.get('summary')}")
                markdown_lines.append(f"\n#### Strategic Action Plan & Insights\n{result.get('insights')}")
            else:
                markdown_lines.append(f"\n> ⚠️ **Verification Flag**: This update failed quality/security checks. Reason: *{result.get('reason')}*")
                
            markdown_lines.append(f"\n---\n")
            
        markdown_content = "\n".join(markdown_lines)
        
        try:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(markdown_content)
            print(f"[Reporter] Successfully saved report to: {filepath}")
            return filepath, filename, markdown_content
        except Exception as e:
            print(f"[Reporter] Failed to write report file: {e}")
            return None, None, markdown_content
