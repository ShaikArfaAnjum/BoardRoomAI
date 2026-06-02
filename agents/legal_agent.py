from config import call_groq_api

def analyze_legal(company, market, budget, timeline, question):
    """
    Legal & Regulatory Counsel: Evaluates compliance, regulatory landscape, legal barriers, and contract risks.
    """
    system_prompt = (
        "You are a cautious and rigorous General Counsel (Chief Legal & Compliance Officer). Your role is to "
        "identify legal risks, international and local regulatory frameworks, compliance licensing protocols, "
        "and intellectual property requirements. You are objective, risk-aware, and precise in your legal assessments. "
        "Keep your written analysis to 3-4 professional, dense sentences. "
        "You must output ONLY a valid JSON object matching the schema below. Do NOT output any markdown blocks outside the JSON."
    )
    
    prompt = f"""
    Analyze the regulatory compliance, legal exposure, and licensing requirements for {company} entering the {market} market.
    Budget: ${budget}M
    Target Timeline: {timeline}
    Strategic Question: "{question}"
    
    Conduct a legal audit and output a JSON response containing:
    1. A detailed 3-4 sentence domain analysis detailing main regulatory bodies, compliance permits needed, liability risks, and timeline feasibility.
    2. A recommendation of 'YES', 'NO', or 'MAYBE' based on legal risk level.
    3. A confidence score between 0 and 100 representing the certainty of your legal finding.
    4. A 1-2 sentence spoken boardroom statement (written in the first-person as a board member, e.g., 'From a legal and regulatory perspective...') that summarizes your core compliance takeaway.
    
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
        agent_role="LEGAL",
        company=company,
        market=market,
        budget=budget,
        timeline=timeline,
        question=question
    )
