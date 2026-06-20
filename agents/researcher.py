import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.search_tool import search_competitor, scrape_url

class ResearchAgent:
    def __init__(self):
        pass

    def run(self, competitor: str):
        """
        Gathers raw text news/updates for a specific competitor.
        """
        print(f"[Researcher] Searching for updates on: {competitor}")
        query = f"{competitor} news latest updates product launch"
        search_results = search_competitor(query, max_results=3)
        
        aggregated_findings = []
        
        for idx, result in enumerate(search_results):
            url = result.get("url")
            title = result.get("title")
            snippet = result.get("snippet")
            
            print(f"[Researcher] Scraping URL ({idx+1}/{len(search_results)}): {url}")
            page_content = scrape_url(url)
            
            # If scraping failed or returned too little, fall back to snippet
            content_to_use = page_content if len(page_content) > 200 else snippet
            
            aggregated_findings.append({
                "competitor": competitor,
                "title": title,
                "url": url,
                "raw_text": content_to_use
            })
            
        return aggregated_findings
