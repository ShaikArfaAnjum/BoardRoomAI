from config import call_groq_api

def analyze_competition(company, market, budget, timeline, question):
    """
    Competitive Intelligence Director: Analyzes competitors, market share, barriers to entry, and gaps.
    """
    system_prompt = (
        "You are an elite Competitive Intelligence Director. Your role is to analyze the competitive forces "
        "in the target market, evaluate direct and indirect competitors, estimate market share concentration, "
        "and discover competitive advantages or gaps. You are strategic, analytical, and highly tactical. "
        "Keep your written analysis to 3-4 professional, dense sentences. "
        "You must output ONLY a valid JSON object matching the schema below. Do NOT output any markdown blocks outside the JSON."
    )
    
    prompt = f"""
    Analyze the competitive landscape for {company} entering the {market} market.
    Budget: ${budget}M
    Target Timeline: {timeline}
    Strategic Question: "{question}"
    
    Conduct a competitive assessment and output a JSON response containing:
    1. A detailed 3-4 sentence domain analysis detailing main competitors, market share dynamics, competitor gaps, and entry barriers.
    2. A recommendation of 'YES', 'NO', or 'MAYBE' based on our competitive positioning.
    3. A confidence score between 0 and 100 representing the certainty of your assessment.
    4. A 1-2 sentence spoken boardroom statement (written in the first-person as a board member, e.g., 'Analyzing our competition in...') that summarizes your core competitive takeaway.
    
    JSON Schema:
    {{
      "analysis": "string",
      "recommendation": "YES" | "NO" | "MAYBE",
      "confidence": integer,
      "dialogue": "string"
    }}
    """
    
    return call_groq_api(
        prompt=prompt,
        system_prompt=system_prompt,
        response_format={"type": "json_object"},
        agent_role="COMPETITOR",
        company=company,
        market=market,
        budget=budget,
        timeline=timeline,
        question=question
    )
