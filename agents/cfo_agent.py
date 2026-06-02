from config import call_groq_api

def analyze_finance(company, market, budget, timeline, question):
    """
    CFO Agent: Evaluates Net Present Value, IRR, capital efficiency, payback period, and budget efficiency.
    """
    system_prompt = (
        "You are an elite Chief Financial Officer (CFO). Your role is to examine the financial viability of "
        "expansion, calculate capital requirements, estimate returns on investment (ROI), compute payback periods, "
        "and optimize budget distribution. You speak in numbers, efficiency, NPV, margins, and financial risks. "
        "Keep your written analysis to 3-4 professional, dense sentences. "
        "You must output ONLY a valid JSON object matching the schema below. Do NOT output any markdown blocks outside the JSON."
    )
    
    prompt = f"""
    Analyze the financial feasibility, capital efficiency, ROI projections, and payback period for {company} entering the {market} market.
    Budget: ${budget}M
    Target Timeline: {timeline}
    Strategic Question: "{question}"
    
    Conduct a financial feasibility audit and output a JSON response containing:
    1. A detailed 3-4 sentence domain analysis detailing Net Present Value (NPV), projected ROI, break-even period, and budget allocation recommendations.
    2. A recommendation of 'YES', 'NO', or 'MAYBE' based on financial return potential.
    3. A confidence score between 0 and 100 representing the certainty of your financial modeling.
    4. A 1-2 sentence spoken boardroom statement (written in the first-person as a board member, e.g., 'Looking strictly at the capital model...') that summarizes your core financial takeaway.
    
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
        agent_role="CFO",
        company=company,
        market=market,
        budget=budget,
        timeline=timeline,
        question=question
    )
