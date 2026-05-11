import os
from google import genai
from src.state import AgentState

def writer_agent(state: AgentState):
    """
    Synthesizes all research data into a final, polished report in ONE pass.
    """
    print("✍️ WRITER: Compiling final report from all research data...")
    
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    
    # Consolidate all research data into a single string for the prompt
    full_context = ""
    for topic, research in state["research_data"].items():
        full_context += f"### {topic}\n{research}\n\n"
    
    prompt = f"""
    You are a World-Class Market Analyst and Editor.
    
    MAIN TOPIC: {state['topic']}
    
    CONSOLIDATED RESEARCH DATA:
    {full_context}
    
    Task: Write a comprehensive, high-quality Market Research Report.
    - Structure it with clear headings based on the research topics.
    - Synthesize the raw data into cohesive, professional paragraphs.
    - Include data points, statistics, and citations from the research notes.
    - Maintain an objective, analytical, and professional tone throughout.
    - Provide an executive summary at the start and a final strategic conclusion.
    - Use Markdown formatting perfectly.
    
    This is the FINAL version of the report. Make it impressive.
    """
    
    try:
        from src.utils import generate_with_retry
        response = generate_with_retry(
            model_client=client,
            model_id="gemini-3.1-flash-lite",
            contents=prompt
        )
        final_report = response.text
    except Exception as e:
        print(f"❌ WRITER Error: {e}")
        final_report = "Error generating final report."
        
    print("✍️ WRITER: Final report compiled.")
    return {"final_report": final_report}

