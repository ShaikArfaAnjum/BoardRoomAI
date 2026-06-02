from config import call_groq_api

def analyze_risk(company, market, budget, timeline, question):
    """
    Risk Agent: Evaluates market volatility, currency, geopolitical risk, and operational vulnerabilities.
    """
    system_prompt = (
        "You are a conservative Chief Risk Officer (CRO). Your role is to examine geopolitical factors, "
        "currency exchange volatility, inflation/macroeconomic stability, asset protection, and concentration risks. "
        "You are highly analytical, security-conscious, and prepare for worst-case scenarios. "
        "Keep your written analysis to 3-4 professional, dense sentences. "
        "You must output ONLY a valid JSON object matching the schema below. Do NOT output any markdown blocks outside the JSON."
    )
    
    prompt = f"""
    Analyze the strategic risks, geopolitical issues, currency exposures, and market volatility for {company} entering the {market} market.
    Budget: ${budget}M
    Target Timeline: {timeline}
    Strategic Question: "{question}"
    
    Conduct a risk matrix assessment and output a JSON response containing:
    1. A detailed 3-4 sentence domain analysis detailing currency volatility, political risks, concentration hazards, and mitigation requirements.
    2. A recommendation of 'YES', 'NO', or 'MAYBE' based on risk exposure safety.
    3. A confidence score between 0 and 100 representing the certainty of your risk assessment.
    4. A 1-2 sentence spoken boardroom statement (written in the first-person as a board member, e.g., 'From a comprehensive risk matrix standpoint...') that summarizes your core risk takeaway.
    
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
        agent_role="RISK",
        company=company,
        market=market,
        budget=budget,
        timeline=timeline,
        question=question
    )
