import os
import re
import json
import time
import random
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.1-70b-versatile")

# Helper to determine if we should run in simulated/mock mode
def check_is_mock():
    key = os.getenv("GROQ_API_KEY", "")
    return not key or key.strip() == "" or key.strip() == "gsk_your_key_here"

IS_MOCK = check_is_mock()

# Initialize Groq Client safely
client = None
if not IS_MOCK:
    try:
        client = Groq(api_key=GROQ_API_KEY)
    except Exception as e:
        print(f"Failed to initialize Groq client: {e}. Switching to mock execution.")
        IS_MOCK = True

def generate_mock_response(agent_role, company, market, budget, timeline, question):
    """
    Generates realistic, tailored mock answers based on agent role and input parameters.
    This guarantees a functional, beautiful simulation when no Groq API key is supplied.
    """
    # Sleep to simulate real API network latency and give that professional "thinking" feel
    time.sleep(1.5)
    
    question_lower = question.lower()
    
    # Simple heuristics to determine if question is favorable, challenging, or risky
    is_risky = any(x in question_lower for x in ["risky", "crypto", "volatile", "dangerous", "unstable", "war", "russia"])
    is_high_budget = budget > 250
    is_short_timeline = "6" in timeline or "month" in timeline
    
    # 1. RESEARCHER Mock Response
    if agent_role == "RESEARCHER":
        tam = budget * random.uniform(3.5, 8.0)
        growth = random.uniform(8.5, 18.0)
        confidence = random.randint(75, 92)
        
        if is_risky:
            rec = "MAYBE"
            analysis = f"The target market in {market} presents high volatility despite a significant TAM of ${tam:.1f}M. While customer interest is active, structural demand indicators are erratic. Customer acquisition costs are expected to fluctuate dramatically in the initial phases."
            dialogue = f"Our research indicates the {market} TAM is highly lucrative at around ${tam:.1f}M, but structural demand is extremely volatile right now."
        elif is_high_budget:
            rec = "YES"
            analysis = f"Analyzing {market} for {company} reveals an outstanding growth opportunity with a projected CAGR of {growth:.1f}%. The Addressable Market (TAM) is currently estimated at ${tam:.1f}M. Customer adoption curves are highly favorable for enterprise solutions, supporting a substantial deployment of resources."
            dialogue = f"TAM is massive at ${tam:.1f}M with a CAGR of {growth:.1f}%. Customer demographics align perfectly with {company}'s value proposition!"
        else:
            rec = "YES"
            analysis = f"The {market} shows solid core indicators with a TAM of ${tam:.1f}M and an annual growth rate of {growth:.1f}%. Target customer segments display high dissatisfaction with current market options, signaling a major opportunity for {company} to capture early market share."
            dialogue = f"Market size looks highly appealing at ${tam:.1f}M. Customer segments are showing significant interest and low loyalty to incumbents."
            
        return {
            "analysis": analysis,
            "recommendation": rec,
            "confidence": confidence,
            "dialogue": dialogue
        }
        
    # 2. COMPETITOR Mock Response
    elif agent_role == "COMPETITOR":
        confidence = random.randint(70, 88)
        if is_risky or is_high_budget:
            rec = "MAYBE"
            analysis = f"The competitor landscape in {market} is dominated by three entrenched incumbents holding a combined 68% market share. However, they suffer from technological debt and slow product cycles, which leaves a valuable gap for {company}'s agile solutions."
            dialogue = "Incumbents are slow and heavy, but they do control 68% of the market share. We must move with extreme precision."
        else:
            rec = "YES"
            analysis = f"There is low to moderate direct competition in the niche {company} is targeting within {market}. Incumbents have ignored customized service offerings, providing an immediate pathway for us to secure high-value contracts and capitalize on customer churn."
            dialogue = "Direct competitors are asleep at the wheel here. Their lack of modern features leaves a wide-open gap for our expansion."
            
        return {
            "analysis": analysis,
            "recommendation": rec,
            "confidence": confidence,
            "dialogue": dialogue
        }
        
    # 3. LEGAL Mock Response
    elif agent_role == "LEGAL":
        confidence = random.randint(65, 85)
        if is_risky:
            rec = "NO"
            analysis = f"Expanding to {market} triggers extensive regulatory compliance audits and severe licensing hurdles. Current regulatory changes introduce major risk exposure, potentially leading to costly legal injunctions or strict operations oversight."
            dialogue = "I must raise a red flag. The regulatory environment in this domain is highly unstable and carries extreme compliance liabilities."
        elif is_short_timeline:
            rec = "MAYBE"
            analysis = f"Completing the required regulatory approvals for {company} in {market} usually requires 9 to 12 months. Attempting to launch within a shorter timeline creates substantial compliance risks and could lead to operational shut-down threats."
            dialogue = "A timeline under 1 year is incredibly tight for compliance. We risk running into severe bureaucratic delays."
        else:
            rec = "YES"
            analysis = f"The regulatory framework in {market} is well-established, transparent, and predictable. Standard compliance permits can be obtained within 4-6 months with moderate effort, presenting no significant blocking legal hurdles for {company}."
            dialogue = "Regulations are structured and stable. Compliance is standard and manageable within our normal operating guidelines."
            
        return {
            "analysis": analysis,
            "recommendation": rec,
            "confidence": confidence,
            "dialogue": dialogue
        }

    # 4. OPERATIONS Mock Response
    elif agent_role == "OPERATIONS":
        confidence = random.randint(70, 90)
        if is_high_budget and is_short_timeline:
            rec = "MAYBE"
            analysis = f"Deploying a ${budget}M operation on a short timeline is highly complex. Supply chain constraints, logistics bottlenecks, and local talent acquisition delays pose significant bottlenecks that will require high management overhead to resolve."
            dialogue = "Executing at this scale on such a tight schedule will stress our supply chain and operational teams to their limits."
        else:
            rec = "YES"
            analysis = f"Operational logistics for {company}'s expansion into {market} are highly feasible. We can leverage existing supply networks to reduce setup friction. Key local hires can be onboarded within the first 90 days of green-lighting the project."
            dialogue = "Our operational infrastructure is fully scalable for this. We can leverage standard logistical channels and spin up local offices quickly."
            
        return {
            "analysis": analysis,
            "recommendation": rec,
            "confidence": confidence,
            "dialogue": dialogue
        }

    # 5. RISK Mock Response
    elif agent_role == "RISK":
        confidence = random.randint(75, 90)
        if is_risky:
            rec = "NO"
            analysis = f"Macroeconomic indicators for {market} show severe geopolitical friction and currency risk. Any major capital outlay is exposed to asset devaluation and supply chains being cut off by trade disputes."
            dialogue = "The geopolitical risk matrix here is flashing red. We face significant currency and structural exposures that we cannot easily hedge."
        elif is_high_budget:
            rec = "MAYBE"
            analysis = f"Committing ${budget}M concentration risk to a single expansion target is a high-exposure move. While the opportunity is highly promising, macro-environmental factors necessitate a phased investment plan to protect capital reserves."
            dialogue = "Investing ${budget}M all at once introduces severe concentration risk. I highly advise a phased, milestone-based approach."
        else:
            rec = "YES"
            analysis = f"The risk profile for {market} is low. Currency volatility is well under 3% annually, and political stability indicators are outstanding. Operational risks are fully mitigated by local partnership agreements."
            dialogue = "Risk exposure is comfortably within our tolerance limits. Geopolitical and financial environments are exceptionally stable."
            
        return {
            "analysis": analysis,
            "recommendation": rec,
            "confidence": confidence,
            "dialogue": dialogue
        }

    # 6. CFO Mock Response
    elif agent_role == "CFO":
        confidence = random.randint(80, 95)
        roi = random.uniform(18.0, 32.0) if not is_risky else random.uniform(5.0, 12.0)
        payback = random.uniform(1.8, 3.2) if not is_short_timeline else random.uniform(3.5, 5.0)
        
        if is_risky:
            rec = "NO"
            analysis = f"From a capital efficiency standpoint, the projected return on investment (ROI) is a meager {roi:.1f}% against a high weighted average cost of capital. The payback period extends beyond acceptable limits, making this an inefficient allocation of capital."
            dialogue = f"The numbers simply do not add up. A {roi:.1f}% ROI is far too low to justify locking up our capital reserves in this high-risk project."
        elif is_high_budget:
            rec = "YES"
            analysis = f"The financial model for a ${budget}M investment shows a robust Net Present Value (NPV) with an internal rate of return (IRR) of {roi:.1f}%. Payback period is calculated at {payback:.1f} years. We possess sufficient cash reserves to fund this without raising debt."
            dialogue = f"Financial projections are outstanding. We see a strong projected IRR of {roi:.1f}% and a payback period of just {payback:.1f} years. This is a very efficient deploy of capital."
        else:
            rec = "YES"
            analysis = f"Our budget of ${budget}M is perfectly optimized for this target market entry. Break-even analysis indicates profitability within {payback:.1f} years, with an estimated ROI of {roi:.1f}%. Cash flows will be self-sustaining within 12 months."
            dialogue = f"Our financial model projects break-even at {payback:.1f} years with a highly attractive {roi:.1f}% ROI. It is a highly sound financial venture."
            
        return {
            "analysis": analysis,
            "recommendation": rec,
            "confidence": confidence,
            "dialogue": dialogue
        }

    # 7. CEO Mock Response
    elif agent_role == "CEO":
        confidence = random.randint(80, 96)
        if is_risky:
            dec = "REJECT EXPANSION"
            rationale = f"Based on the unanimous concern from Risk, Legal, and the CFO regarding high regulatory barriers, poor capital efficiency, and severe macro risks, expanding into {market} is rejected. We will focus our resources on safer growth initiatives."
            dialogue = "I have made the final call. The risk profile is too steep and the financial returns are too low. We are rejecting this expansion."
        elif is_short_timeline or is_high_budget:
            dec = "DELAY ENTRY"
            rationale = f"While the market opportunity is large, operations stresses and CFO warnings on capital concentration warrant caution. We will delay our entry into {market} by 6 months to establish local partnerships and secure compliance frameworks."
            dialogue = "The board has spoken. While the opportunity is massive, we must delay entry to properly mitigate operations bottlenecks and build a phased launch model."
        else:
            dec = "ENTER MARKET"
            rationale = f"The board has reached a strong consensus. With outstanding market metrics, high CFO yield projections, clear legal frameworks, and strong operational readiness, we are green-lighting immediate expansion into {market}."
            dialogue = f"This is an absolute green-light. The board consensus is highly favorable. Let's initiate the {market} expansion immediately!"
            
        return {
            "analysis": rationale,
            "recommendation": dec,
            "confidence": confidence,
            "dialogue": dialogue
        }

def call_groq_api(prompt, system_prompt=None, response_format=None, agent_role="RESEARCHER", company="", market="", budget=100, timeline="1 Year", question=""):
    """
    Safely dispatches a prompt to the Groq API.
    If the API fails, is missing, or is in mock mode, it switches seamlessly to mock data generation.
    """
    global IS_MOCK, client
    
    if IS_MOCK:
        return generate_mock_response(agent_role, company, market, budget, timeline, question)
        
    try:
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        
        # Determine active model
        model_name = GROQ_MODEL if GROQ_MODEL else "llama-3.1-70b-versatile"
        
        # Make the LLM call
        # We can configure response_format if Groq supports JSON mode (which it does via {"type": "json_object"})
        kwargs = {
            "messages": messages,
            "model": model_name,
            "temperature": 0.2,
        }
        
        if response_format and response_format.get("type") == "json_object":
            kwargs["response_format"] = response_format
            
        completion = client.chat.completions.create(**kwargs)
        result_text = completion.choices[0].message.content
        
        # Clean and parse JSON response
        try:
            # Look for JSON structure if LLM wrapped it in markdown code blocks
            if "```json" in result_text:
                json_content = re.search(r"```json\s*(.*?)\s*```", result_text, re.DOTALL).group(1)
            elif "```" in result_text:
                json_content = re.search(r"```\s*(.*?)\s*```", result_text, re.DOTALL).group(1)
            else:
                json_content = result_text.strip()
                
            parsed = json.loads(json_content)
            
            # Standardize recommendations and keys
            rec = str(parsed.get("recommendation", "MAYBE")).upper()
            
            # Map recommendation values
            if rec in ["YES", "ENTER", "ENTER MARKET"]:
                rec_val = "YES" if agent_role != "CEO" else "ENTER MARKET"
            elif rec in ["NO", "REJECT", "REJECT EXPANSION"]:
                rec_val = "NO" if agent_role != "CEO" else "REJECT EXPANSION"
            else:
                rec_val = "MAYBE" if agent_role != "CEO" else "DELAY ENTRY"
                
            return {
                "analysis": parsed.get("analysis", result_text),
                "recommendation": rec_val,
                "confidence": int(parsed.get("confidence", 70)),
                "dialogue": parsed.get("dialogue", parsed.get("analysis", result_text)[:150] + "...")
            }
            
        except Exception as parse_err:
            print(f"Error parsing Groq response as JSON: {parse_err}. Raw text: {result_text}")
            # Robust fallback parsed directly from text analysis
            rec_val = "MAYBE" if agent_role != "CEO" else "DELAY ENTRY"
            if "yes" in result_text.lower() or "enter" in result_text.lower():
                rec_val = "YES" if agent_role != "CEO" else "ENTER MARKET"
            elif "no" in result_text.lower() or "reject" in result_text.lower():
                rec_val = "NO" if agent_role != "CEO" else "REJECT EXPANSION"
                
            return {
                "analysis": result_text[:400],
                "recommendation": rec_val,
                "confidence": 75,
                "dialogue": result_text[:150] + "..."
            }
            
    except Exception as e:
        print(f"Groq API call failed: {e}. Falling back to mock data.")
        # Fall back to high quality mock data so the simulation continues flawlessly
        return generate_mock_response(agent_role, company, market, budget, timeline, question)
