def calculate_consensus(board_reports):
    """
    Aggregates the individual recommendations and confidence scores of the 6 core agents
    to calculate 4 high-level strategic business metrics:
    - Opportunity Score
    - Risk Index (Lower is better/safer, or stability score. Let's compute stable security index where 100% is perfectly safe)
    - Market Readiness
    - Financial Feasibility
    """
    # Mapping table for recommendations to score values
    score_map = {
        "YES": 100.0,
        "MAYBE": 50.0,
        "NO": 0.0
    }
    
    # Extract reports with defaults if an agent fails
    researcher = board_reports.get("RESEARCHER", {"recommendation": "MAYBE", "confidence": 70})
    competitor = board_reports.get("COMPETITOR", {"recommendation": "MAYBE", "confidence": 70})
    legal = board_reports.get("LEGAL", {"recommendation": "MAYBE", "confidence": 70})
    operations = board_reports.get("OPERATIONS", {"recommendation": "MAYBE", "confidence": 70})
    risk = board_reports.get("RISK", {"recommendation": "MAYBE", "confidence": 70})
    cfo = board_reports.get("CFO", {"recommendation": "MAYBE", "confidence": 70})
    
    # 1. Opportunity Score (Based on Market Size/TAM and Competitive Gap)
    opp_res_score = score_map.get(researcher.get("recommendation", "MAYBE"), 50.0)
    opp_comp_score = score_map.get(competitor.get("recommendation", "MAYBE"), 50.0)
    # Weighted by their confidence scores
    opp_weight = (researcher.get("confidence", 70) + competitor.get("confidence", 70)) or 140
    opportunity_score = int(
        ((opp_res_score * researcher.get("confidence", 70)) + 
         (opp_comp_score * competitor.get("confidence", 70))) / opp_weight
    )
    
    # 2. Risk Mitigation Score (Higher means more stable / less risk)
    # Legal compliance + risk evaluation.
    # We want a high score to mean "Highly Feasible / Safe" or we can label it clearly in the dashboard.
    risk_leg_score = score_map.get(legal.get("recommendation", "MAYBE"), 50.0)
    risk_cro_score = score_map.get(risk.get("recommendation", "MAYBE"), 50.0)
    risk_weight = (legal.get("confidence", 70) + risk.get("confidence", 70)) or 140
    risk_mitigation_score = int(
        ((risk_leg_score * legal.get("confidence", 70)) + 
         (risk_cro_score * risk.get("confidence", 70))) / risk_weight
    )
    
    # 3. Market Readiness (Combines research TAM, competitor voids, and legal clearance)
    readiness_weight = (researcher.get("confidence", 70) + competitor.get("confidence", 70) + legal.get("confidence", 70)) or 210
    market_readiness = int(
        ((opp_res_score * researcher.get("confidence", 70)) + 
         (opp_comp_score * competitor.get("confidence", 70)) + 
         (risk_leg_score * legal.get("confidence", 70))) / readiness_weight
    )
    
    # 4. Financial Feasibility (CFO analysis + Operations execution cost feasibility)
    fin_cfo_score = score_map.get(cfo.get("recommendation", "MAYBE"), 50.0)
    fin_ops_score = score_map.get(operations.get("recommendation", "MAYBE"), 50.0)
    fin_weight = (cfo.get("confidence", 70) * 1.5 + operations.get("confidence", 70)) or 175
    financial_feasibility = int(
        ((fin_cfo_score * cfo.get("confidence", 70) * 1.5) + 
         (fin_ops_score * operations.get("confidence", 70))) / fin_weight
    )
    
    return {
        "opportunity_score": max(5, min(100, opportunity_score)),
        "risk_mitigation_score": max(5, min(100, risk_mitigation_score)),
        "market_readiness": max(5, min(100, market_readiness)),
        "financial_feasibility": max(5, min(100, financial_feasibility))
    }
