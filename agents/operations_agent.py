from config import call_groq_api

def analyze_operations(company, market, budget, timeline, question):
    """
    Operations Agent: Evaluates supply chain, staffing, execution feasibility, and physical/digital infrastructure.
    """
    system_prompt = (
        "You are an elite Chief Operating Officer (COO). Your role is to examine the logistical feasibility of "
        "expansion, evaluate supply chain networks, distribution channels, staffing and local talent acquisition, "
        "physical/digital infrastructure requirements, and project schedule realism. You are execution-oriented, practical, "
        "and deeply familiar with logistics. "
        "Keep your written analysis to 3-4 professional, dense sentences. "
        "You must output ONLY a valid JSON object matching the schema below. Do NOT output any markdown blocks outside the JSON."
    )
    
    prompt = f"""
    Analyze the operational requirements, logistics, supply chain, staffing, and feasibility for {company} entering the {market} market.
    Budget: ${budget}M
    Target Timeline: {timeline}
    Strategic Question: "{question}"
    
    Conduct an operational audit and output a JSON response containing:
    1. A detailed 3-4 sentence domain analysis detailing infrastructure requirements, talent acquisition, supply chain stability, and schedule realism.
    2. A recommendation of 'YES', 'NO', or 'MAYBE' based on logistical feasibility.
    3. A confidence score between 0 and 100 representing the certainty of your operational assessment.
    4. A 1-2 sentence spoken boardroom statement (written in the first-person as a board member, e.g., 'To address operational execution...') that summarizes your core logistical takeaway.
    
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
        agent_role="OPERATIONS",
        company=company,
        market=market,
        budget=budget,
        timeline=timeline,
        question=question
    )
