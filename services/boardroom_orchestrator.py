import time
from agents.researcher_agent import analyze_market
from agents.competitor_agent import analyze_competition
from agents.legal_agent import analyze_legal
from agents.operations_agent import analyze_operations
from agents.risk_agent import analyze_risk
from agents.cfo_agent import analyze_finance
from agents.ceo_agent import analyze_ceo
from services.consensus_engine import calculate_consensus

# List of the 6 core agents, their display names, colors, and executive roles
CORE_AGENTS = [
    {
        "id": "RESEARCHER",
        "name": "Market Researcher",
        "icon": "🔵",
        "color": "#00D4FF", # Cyan
        "function": analyze_market
    },
    {
        "id": "COMPETITOR",
        "name": "Competitive Intelligence",
        "icon": "🟡",
        "color": "#FFB800", # Gold
        "function": analyze_competition
    },
    {
        "id": "LEGAL",
        "name": "General Counsel",
        "icon": "⚖️",
        "color": "#9E9E9E", # Gray
        "function": analyze_legal
    },
    {
        "id": "OPERATIONS",
        "name": "Chief Operating Officer",
        "icon": "⚙️",
        "color": "#00FF88", # Green
        "function": analyze_operations
    },
    {
        "id": "RISK",
        "name": "Chief Risk Officer",
        "icon": "🔴",
        "color": "#FF6B6B", # Red
        "function": analyze_risk
    },
    {
        "id": "CFO",
        "name": "Chief Financial Officer",
        "icon": "💰",
        "color": "#FFD700", # Gold
        "function": analyze_finance
    }
]

def run_boardroom_session(company, market, budget, timeline, question, progress_callback=None):
    """
    Executes the full boardroom simulation from inputs to final decision.
    Runs each core agent, triggers the consensus engine, and has the CEO make the final call.
    Uses an optional progress_callback to send updates to the Streamlit UI in real-time.
    """
    board_reports = {}
    transcript = []
    
    # 1. Execute Core Agents
    for agent_info in CORE_AGENTS:
        agent_id = agent_info["id"]
        
        # Trigger progress callback if provided
        if progress_callback:
            progress_callback(agent_id, "THINKING", None, None)
            
        # Run agent analysis
        agent_fn = agent_info["function"]
        report = agent_fn(
            company=company,
            market=market,
            budget=budget,
            timeline=timeline,
            question=question
        )
        
        board_reports[agent_id] = report
        
        # Add to transcript
        dialogue_msg = {
            "agent_id": agent_id,
            "name": agent_info["name"],
            "icon": agent_info["icon"],
            "color": agent_info["color"],
            "recommendation": report.get("recommendation", "MAYBE"),
            "confidence": report.get("confidence", 70),
            "dialogue": report.get("dialogue", ""),
            "analysis": report.get("analysis", "")
        }
        transcript.append(dialogue_msg)
        
        # Calculate current interim metrics to update confidence live
        interim_consensus = calculate_consensus(board_reports)
        
        if progress_callback:
            progress_callback(agent_id, "COMPLETED", dialogue_msg, interim_consensus)
            
        # Small delay for pacing and visual immersion
        time.sleep(1.0)
        
    # 2. Run Consensus Engine for final core metrics
    consensus_metrics = calculate_consensus(board_reports)
    
    # 3. Execute CEO Agent for final decision
    if progress_callback:
        progress_callback("CEO", "THINKING", None, None)
        
    ceo_report = analyze_ceo(
        company=company,
        market=market,
        budget=budget,
        timeline=timeline,
        question=question,
        board_reports=board_reports
    )
    
    board_reports["CEO"] = ceo_report
    
    ceo_dialogue_msg = {
        "agent_id": "CEO",
        "name": "Chief Executive Officer",
        "icon": "🎯",
        "color": "#FFD700",
        "recommendation": ceo_report.get("recommendation", "DELAY ENTRY"),
        "confidence": ceo_report.get("confidence", 80),
        "dialogue": ceo_report.get("dialogue", ""),
        "analysis": ceo_report.get("analysis", "")
    }
    transcript.append(ceo_dialogue_msg)
    
    if progress_callback:
        progress_callback("CEO", "COMPLETED", ceo_dialogue_msg, consensus_metrics)
        
    # Compile full results package
    results = {
        "company": company,
        "market": market,
        "budget": budget,
        "timeline": timeline,
        "question": question,
        "timestamp": time.time(),
        "board_reports": board_reports,
        "transcript": transcript,
        "consensus_metrics": consensus_metrics,
        "ceo_decision": ceo_report.get("recommendation", "DELAY ENTRY"),
        "ceo_confidence": ceo_report.get("confidence", 80),
        "ceo_rationale": ceo_report.get("analysis", "")
    }
    
    return results
