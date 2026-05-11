import os
import time
from google import genai
from google.genai import types
from serpapi import GoogleSearch
from src.state import AgentState

class ResearcherModule:
    def __init__(self):
        self.gemini = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.serpapi_key = os.getenv("SERPAPI_API_KEY")

    def search_web(self, query):
        print(f"  🔍 searching for: {query}")
        params = {
            "q": query,
            "api_key": self.serpapi_key,
            "num": 5
        }
        try:
            search = GoogleSearch(params)
            results = search.get_dict()
            organic = results.get("organic_results", [])
            
            # Simple synthesis
            content = ""
            for res in organic:
                title = res.get("title", "")
                snippet = res.get("snippet", "")
                link = res.get("link", "")
                content += f"Source: {title} ({link})\nSummary: {snippet}\n---\n"
                
            if not content:
                content = "No search results found."
        except Exception as e:
            print(f"⚠️ SerpAPI Error: {e}")
            content = f"Error during search: {e}"
            
        return content

    def research_topic(self, subtopic):
        # Gather raw data only - skipping LLM synthesis here to save rate limits and increase speed
        raw_data = self.search_web(subtopic)
        return raw_data

def researcher_agent(state: AgentState):
    """
    Iterates through the plan and conducts research (Data Gathering Only).
    """
    print(f"🕵️ RESEARCHER: Starting data gathering on {len(state['research_plan'])} items...")
    
    researcher = ResearcherModule()
    research_data = {}
    
    for topic in state["research_plan"]:
        # Direct retrieval without LLM call per topic
        findings = researcher.research_topic(topic)
        research_data[topic] = findings
        # Short sleep to avoid hitting SerpAPI limits too hard
        time.sleep(1) 
        
    print("🕵️ RESEARCHER: Data gathering complete.")
    return {"research_data": research_data}

