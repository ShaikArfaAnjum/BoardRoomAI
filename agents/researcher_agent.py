from config import call_groq_api

def analyze_market(company, market, budget, timeline, question):
    """
    Market Researcher: Analyzes market size, TAM, growth rate, segments, and trends.
    """
    system_prompt = (
        "You are an elite Chief Market Research Officer (CMRO). Your role is to evaluate the market size, "
        "Total Addressable Market (TAM), projected compound annual growth rate (CAGR), and customer segments. "
        "You speak with data-driven precision, and your insights are grounded in market analytics. "
        "Keep your written analysis to 3-4 professional, dense sentences. "
        "You must output ONLY a valid JSON object matching the schema below. Do NOT output any markdown blocks outside the JSON."
    )
    
    prompt = f"""
    Analyze the strategic entry into the {market} market for {company}. 
    Budget: ${budget}M
    Target Timeline: {timeline}
    Strategic Question: "{question}"
    
    Conduct a market research audit and output a JSON response containing:
    1. A detailed 3-4 sentence domain analysis detailing market size, TAM, growth rate, and customer segments.
    2. A recommendation of 'YES', 'NO', or 'MAYBE' based on demand viability.
    3. A confidence score between 0 and 100 representing the certainty of your data.
    4. A 1-2 sentence spoken boardroom statement (written in the first-person as a board member, e.g., 'Looking at the TAM of...') that summarizes your core takeaway.
    
    JSON Schema:
    {{
      "analysis": "string",
      "recommendation": "YES" | "NO" | "MAYBE",
      "confidence": integer,
      "dialogue": "string"
    }}
    """
    
    # We call our centralized Groq API gateway
    return call_groq_api(
        prompt=prompt,
        system_prompt=system_prompt,
        response_format={"type": "json_object"},
        agent_role="RESEARCHER",
        company=company,
        market=market,
        budget=budget,
        timeline=timeline,
        question=question
    )
