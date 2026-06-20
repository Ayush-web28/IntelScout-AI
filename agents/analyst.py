import os
import json
import re
from dotenv import load_dotenv

load_dotenv()

class AnalysisAgent:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.has_gemini = False
        
        if self.api_key:
            try:
                # Try importing the new google-genai SDK
                from google import genai
                self.client = genai.Client(api_key=self.api_key)
                self.has_gemini = True
                print("[Analyst] Successfully initialized Google GenAI client.")
            except Exception as e:
                print(f"[Analyst] Failed to initialize Google GenAI client ({e}). Attempting fallback to google-generativeai...")
                try:
                    import google.generativeai as generativeai
                    generativeai.configure(api_key=self.api_key)
                    self.generativeai = generativeai
                    self.has_gemini = True
                    print("[Analyst] Successfully initialized google-generativeai fallback client.")
                except Exception as ex:
                    print(f"[Analyst] All Gemini SDK initializations failed ({ex}). Using rule-based analyzer.")

    def run(self, findings):
        """
        Analyzes a list of findings and returns structured intelligence metrics.
        """
        print(f"[Analyst] Analyzing {len(findings)} research findings...")
        analyzed_results = []
        
        for finding in findings:
            raw_text = finding.get("raw_text", "")
            competitor = finding.get("competitor", "")
            source_title = finding.get("title", "")
            source_url = finding.get("url", "")
            
            if self.has_gemini:
                analysis = self._analyze_with_gemini(competitor, source_title, raw_text)
                if analysis:
                    analysis["url"] = source_url
                    analysis["competitor"] = competitor
                    analyzed_results.append(analysis)
                    continue
            
            # Fallback to Rule-based Analysis if Gemini isn't available or fails
            analysis = self._analyze_with_rules(competitor, source_title, raw_text)
            analysis["url"] = source_url
            analysis["competitor"] = competitor
            analyzed_results.append(analysis)
            
        return analyzed_results

    def _analyze_with_gemini(self, competitor, title, text):
        prompt = f"""
You are an expert market analyst. Analyze the following scraped competitor update and extract structured details.
Return ONLY a valid JSON object matching this schema. Do not output any markdown formatting like ```json or trailing text.

Schema:
{{
  "title": "Title of the update",
  "category": "One of: Product Launch, Pricing Change, M&A, Partnership, Leadership, Feature Update, General",
  "impact": "One of: Low, Medium, High",
  "summary": "Concise summary of the update",
  "insights": "Actionable insights or strategic actions for a competing business"
}}

Scraped competitor data:
Competitor: {competitor}
Source Title: {title}
Text Content: {text[:3500]}
"""
        try:
            # Try new SDK first
            if hasattr(self, 'client'):
                response = self.client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=prompt,
                )
                text_response = response.text
            else:
                # Try fallback legacy SDK
                model = self.generativeai.GenerativeModel('gemini-1.5-flash')
                response = model.generate_content(prompt)
                text_response = response.text
            
            # Clean response text from markdown block wrappers if present
            cleaned = text_response.strip()
            if cleaned.startswith("```"):
                cleaned = re.sub(r"^```(?:json)?\n", "", cleaned)
                cleaned = re.sub(r"\n```$", "", cleaned)
            
            data = json.loads(cleaned.strip())
            return data
        except Exception as e:
            print(f"[Analyst] Gemini API analysis failed: {e}. Falling back to rule-based analysis.")
            return None

    def _analyze_with_rules(self, competitor, title, text):
        """
        Rule-based NLP analysis fallback.
        """
        text_lower = (title + " " + text).lower()
        
        # Category deduction
        if any(w in text_lower for w in ["price", "pricing", "cost", "subscription", "plan", "billing", "dollars", "$"]):
            category = "Pricing Change"
            impact = "High"
            summary = f"Detected discussion around pricing strategies, fee updates, or subscription tier adjustments for {competitor}."
            insights = "Assess if our pricing structure is competitive. Prepare a defensive sales guide highlighting our cost-effectiveness."
        elif any(w in text_lower for w in ["launch", "release", "introduce", "unveil", "announce", "features", "new product"]):
            category = "Product Launch"
            impact = "High"
            summary = f"{competitor} appears to have announced or launched a new product feature, service, or enhancement."
            insights = "Perform a feature comparison study. Identify gaps in our current product catalog that this competitor release targets."
        elif any(w in text_lower for w in ["acquire", "merger", "buy", "purchase", "acquisition", "m&a"]):
            category = "M&A"
            impact = "High"
            summary = f"{competitor} is engaged in merger, acquisition, or significant buyout activity."
            insights = "Evaluate the newly acquired assets or market share. Check for overlaps in customer segments and target their accounts."
        elif any(w in text_lower for w in ["partner", "collaboration", "integrate", "joint venture"]):
            category = "Partnership"
            impact = "Medium"
            summary = f"{competitor} has established a strategic partnership or integration alliance."
            insights = "Evaluate if we can offer a similar or superior integration. Alert partnership leads to reach out to adjacent players."
        elif any(w in text_lower for w in ["ceo", "founder", "hire", "leadership", "executive", "board"]):
            category = "Leadership"
            impact = "Medium"
            summary = f"Leadership transition or executive team modifications observed at {competitor}."
            insights = "A shift in management might indicate a pivot in strategy. Monitor their product roadmaps closely over the next quarter."
        elif any(w in text_lower for w in ["update", "upgrade", "improvement", "patch", "fix"]):
            category = "Feature Update"
            impact = "Low"
            summary = f"Routine feature iteration, patch release, or platform maintenance updates for {competitor}."
            insights = "Normal engineering maintenance. Ensure our support teams are aware of competitor feature improvements."
        else:
            category = "General"
            impact = "Low"
            summary = f"General news update and market discussions containing mentions of {competitor}."
            insights = "Continue monitoring. Keep track of regular mentions to establish a baseline of brand presence."

        return {
            "title": title if len(title) > 5 else f"Market update from {competitor}",
            "category": category,
            "impact": impact,
            "summary": summary,
            "insights": insights
        }
