import time
import os
import streamlit as st
from ui.styles import inject_custom_css
from ui.components import (
    render_header,
    render_footer,
    render_glass_card,
    render_chat_bubble,
    render_metric_ring,
    render_agent_vote_card,
    clean_html
)
from services.boardroom_orchestrator import run_boardroom_session, CORE_AGENTS
from services.consensus_engine import calculate_consensus
from services.report_generator import generate_pdf_report
from services.session_manager import save_session, load_session, list_sessions
from agents.ceo_agent import analyze_ceo

# Set Streamlit Page Configuration
st.set_page_config(
    page_title="BoardRoomAI - Virtual Executive Boardroom",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 1. Initialize Session States
if "page" not in st.session_state:
    st.session_state.page = "landing"
if "company" not in st.session_state:
    st.session_state.company = ""
if "market" not in st.session_state:
    st.session_state.market = ""
if "budget" not in st.session_state:
    st.session_state.budget = 100
if "timeline" not in st.session_state:
    st.session_state.timeline = "1 Year"
if "question" not in st.session_state:
    st.session_state.question = ""
if "results" not in st.session_state:
    st.session_state.results = None

# Inject stylesheet based on page state (img1 for landing/inputs, img2 for execution/results)
if st.session_state.page in ["landing", "input"]:
    inject_custom_css("img1")
else:
    inject_custom_css("img2")

# Render Master App Header
render_header()

# ==========================================
# PAGE 1: LANDING PAGE
# ==========================================
if st.session_state.page == "landing":
    col1, col2 = st.columns([7, 5])
    
    with col1:
        # Immersive glassmorphic hero callout
        hero_html = """
        <div style="padding: 10px 0;">
            <h2 style="font-size: 30px; color: #FFFFFF; font-family: 'Outfit'; margin-top:0;">
                Convene Your Virtual C-Suite in Seconds.
            </h2>
            <p style="font-size: 15px; line-height: 1.6; color: #B3C3D0;">
                BoardRoomAI connects specialized AI executives—from Market Research and Competitive Intelligence to Legal, Operations, Risk, and CFO—to pressure-test your strategic expansion initiatives. Receive instant analytical debate, weighted metric scores, and a final CEO recommendation.
            </p>
        </div>
        """
        render_glass_card("THE EXECUTIVE AI ADVANTAGE", hero_html, "#00D4FF")
        
        # Start button
        if st.button("START STRATEGIC SESSION 🚀", key="btn_start_landing"):
            st.session_state.page = "input"
            st.rerun()
            
        st.write("")
        
        # Virtual Executive Team Feature Cards
        st.markdown("<h3 style='margin-bottom:15px; color:#00D4FF; font-size:18px;'>YOUR DIGITAL BOARD MEMBERS</h3>", unsafe_allow_html=True)
        
        ag_col1, ag_col2 = st.columns(2)
        with ag_col1:
            st.markdown(
                """
                <div style='background: rgba(22, 29, 36, 0.5); padding: 15px; border-radius: 12px; border-left: 3px solid #00D4FF; margin-bottom: 12px;'>
                    <strong style='color:#FFFFFF; font-size:13px;'>🔵 Market Researcher</strong><br/>
                    <span style='font-size:11.5px; color:#8C9BA5;'>TAM capacity, CAGR demand curves, customer segmentation, & tailwinds.</span>
                </div>
                <div style='background: rgba(22, 29, 36, 0.5); padding: 15px; border-radius: 12px; border-left: 3px solid #9E9E9E; margin-bottom: 12px;'>
                    <strong style='color:#FFFFFF; font-size:13px;'>⚖️ General Counsel</strong><br/>
                    <span style='font-size:11.5px; color:#8C9BA5;'>Compliance, licensing permit hurdles, legal risk & litigation liabilities.</span>
                </div>
                <div style='background: rgba(22, 29, 36, 0.5); padding: 15px; border-radius: 12px; border-left: 3px solid #FF6B6B; margin-bottom: 12px;'>
                    <strong style='color:#FFFFFF; font-size:13px;'>🔴 Chief Risk Officer</strong><br/>
                    <span style='font-size:11.5px; color:#8C9BA5;'>Geopolitics, currency volatility, inflation exposure & supply hazards.</span>
                </div>
                """,
                unsafe_allow_html=True
            )
        with ag_col2:
            st.markdown(
                """
                <div style='background: rgba(22, 29, 36, 0.5); padding: 15px; border-radius: 12px; border-left: 3px solid #FFB800; margin-bottom: 12px;'>
                    <strong style='color:#FFFFFF; font-size:13px;'>🟡 Competitive Intelligence</strong><br/>
                    <span style='font-size:11.5px; color:#8C9BA5;'>Incumbent analysis, competitor shares, product voids & strategic barriers.</span>
                </div>
                <div style='background: rgba(22, 29, 36, 0.5); padding: 15px; border-radius: 12px; border-left: 3px solid #00FF88; margin-bottom: 12px;'>
                    <strong style='color:#FFFFFF; font-size:13px;'>⚙️ Chief Operating Officer</strong><br/>
                    <span style='font-size:11.5px; color:#8C9BA5;'>Logistics feasibility, labor pools, infrastructure scaling & timing.</span>
                </div>
                <div style='background: rgba(22, 29, 36, 0.5); padding: 15px; border-radius: 12px; border-left: 3px solid #FFD700; margin-bottom: 12px;'>
                    <strong style='color:#FFFFFF; font-size:13px;'>💰 Chief Financial Officer</strong><br/>
                    <span style='font-size:11.5px; color:#8C9BA5;'>Net Present Value (NPV), internal yields (IRR), payback terms & allocation.</span>
                </div>
                """,
                unsafe_allow_html=True
            )
            
    with col2:
        # Saved Sessions list
        st.markdown("<h3 style='margin-bottom:15px; color:#FFB800; font-size:18px;'>🏢 BOARDROOM RECS HISTORY</h3>", unsafe_allow_html=True)
        sessions = list_sessions()
        
        if not sessions:
            st.markdown(
                """
                <div style='background: rgba(22, 29, 36, 0.5); padding: 30px; border-radius: 16px; border: 1px dashed rgba(255,255,255,0.1); text-align:center; color:#505F6C;'>
                    <span style='font-size: 24px;'>📂</span><br/>
                    <span style='font-size:12px; margin-top:8px; display:block;'>No past boardroom sessions found on disk. Concurrently launch your first session!</span>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            for s in sessions[:5]: # Show latest 5 sessions
                # Color code recommendation badge
                rec = s.get("decision", "DELAY ENTRY")
                badge_color = "#00FF88" if "ENTER" in rec else "#FF6B6B" if "REJECT" in rec else "#FFB800"
                
                card_html = f"""
                <div style="background: rgba(22, 29, 36, 0.7); border: 1px solid rgba(255,255,255,0.05); border-radius: 12px; padding: 15px; margin-bottom: 12px;">
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
                        <span style="font-weight:700; color:#FFFFFF; font-size:13.5px; font-family:'Outfit';">{s['company']}</span>
                        <span style="background: rgba(255,255,255,0.05); font-size:9.5px; padding:2px 8px; border-radius:10px; color:#8C9BA5;">{s['timeline']}</span>
                    </div>
                    <div style="font-size:11.5px; color:#8C9BA5; margin-bottom:8px;">
                        Target Market: <strong>{s['market']}</strong><br/>
                        Capital investment: <strong>${s['budget']}M</strong>
                    </div>
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <span style="color:{badge_color}; font-size:11px; font-weight:700; letter-spacing:0.5px;">{rec}</span>
                        <span style="font-size:11px; color:#00D4FF; font-weight:600;">Conf: {s['confidence']}%</span>
                    </div>
                </div>
                """
                st.markdown(card_html, unsafe_allow_html=True)
                
                # Load button for this session
                if st.button(f"Open Briefing: {s['company']}", key=f"load_{s['filename']}"):
                    loaded_data = load_session(s['filename'])
                    if loaded_data:
                        st.session_state.results = loaded_data
                        st.session_state.page = "results"
                        st.rerun()

# ==========================================
# PAGE 2: INPUT FORM
# ==========================================
elif st.session_state.page == "input":
    col1, col2 = st.columns([7, 5])
    
    with col1:
        st.markdown("<h2 style='color:#FFFFFF; font-family: Outfit; font-size:24px; margin-top:0;'>CONVENE BOARD OF DIRECTORS</h2>", unsafe_allow_html=True)
        st.markdown("<p style='color:#8C9BA5; font-size:13px; margin-top:-10px; margin-bottom:20px;'>Provide expansion variables to deploy AI analytical models.</p>", unsafe_allow_html=True)
        
        # Standard Streamlit Form with CSS Overrides
        with st.form("boardroom_input_form"):
            company = st.text_input("Company Name", value=st.session_state.company, placeholder="e.g., SpaceX", help="The name of the company seeking strategic advice.")
            market = st.text_input("Target Market / Domain", value=st.session_state.market, placeholder="e.g., European Commercial Satellite Launch Market", help="The specific market territory or sector you plan to enter.")
            
            # Slider
            budget = st.slider("Capital Budget ($ Millions USD)", min_value=1, max_value=500, value=st.session_state.budget, step=5, help="Total allocation budget reserved for this initiative.")
            
            # Dropdown
            timeline = st.selectbox("Strategic Execution Timeline", options=["6 Months", "1 Year", "2 Years", "5 Years"], index=["6 Months", "1 Year", "2 Years", "5 Years"].index(st.session_state.timeline), help="The estimated timeframe set to complete target entry permits and reach full operations.")
            
            # Text area
            question = st.text_area("Strategic Board Question", value=st.session_state.question, placeholder="e.g., Should we expand our satellite launch services to Europe, setting up a launch site in northern Sweden to service commercial constellations?", help="Specify the core strategic problem the board needs to decide.")
            
            # Submit Button
            submit_btn = st.form_submit_key = st.form_submit_button("CONVENE BOARDROOM 🏢")
            
            if submit_btn:
                if not company.strip() or not market.strip() or not question.strip():
                    st.error("❌ Please complete all form inputs before convening the board.")
                else:
                    # Save inputs to session state
                    st.session_state.company = company
                    st.session_state.market = market
                    st.session_state.budget = budget
                    st.session_state.timeline = timeline
                    st.session_state.question = question
                    
                    # Navigate to execution page
                    st.session_state.page = "execution"
                    st.rerun()
                    
        # Small back link
        if st.button("← Back to Landing", key="btn_back_input"):
            st.session_state.page = "landing"
            st.rerun()
            
    with col2:
        st.write("")
        st.write("")
        st.markdown("<h3 style='color:#00D4FF; font-family: Outfit; font-size:16px; margin-bottom:12px;'>STRATEGIC GUIDELINE PROFILE</h3>", unsafe_allow_html=True)
        st.markdown(
            """
            <div class="glass-card" style="border-left:3px solid #00D4FF; padding:20px;">
                <h4 style="margin-top:0; color:#FFFFFF; font-size:14.5px;">Model Core Directives</h4>
                <ul style="font-size:12px; color:#B3C3D0; padding-left:15px; line-height:1.6;">
                    <li><strong>Market Researcher</strong> models demand capacity, TAM volumes, and adoption curves.</li>
                    <li><strong>Competitive Intel</strong> structures incumbent share matrices and identifies product voids.</li>
                    <li><strong>General Counsel</strong> conducts audits for international permit compliance and licensing schedules.</li>
                    <li><strong>Chief Operations Officer</strong> projects supply chain, physical sites, and operational setups.</li>
                    <li><strong>Chief Risk Officer</strong> structures geopolitical, currency, and macro-economic exposure matrices.</li>
                    <li><strong>Chief Financial Officer</strong> evaluates capital allocation yields, payback break-even thresholds, and NPV indicators.</li>
                    <li><strong>CEO Agent</strong> synthesizes consolidated board arguments to formulate the final recommendation.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True
        )

# ==========================================
# PAGE 3: BOARDROOM EXECUTION (LIVE)
# ==========================================
elif st.session_state.page == "execution":
    st.markdown("<h2 style='text-align:center; color:#FFFFFF; font-family: Outfit; font-size:24px; margin-top:0;'>🏢 THE BOARD DEBATE IN PROGRESS</h2>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align:center; color:#8C9BA5; font-size:13px; margin-top:-10px;'>Company: <strong>{st.session_state.company}</strong> | Expansion target: <strong>{st.session_state.market}</strong> | Budget: <strong>${st.session_state.budget}M</strong></p>", unsafe_allow_html=True)
    
    col_status, col_chat = st.columns([5, 7])
    
    # Placeholders for dynamic rendering
    with col_status:
        st.markdown("<h3 style='color:#00D4FF; font-size:16px; margin-bottom:12px;'>BOARD MEMBER ENGAGEMENTS</h3>", unsafe_allow_html=True)
        status_box = st.empty()
        
        st.write("")
        st.markdown("<h3 style='color:#FFB800; font-size:16px; margin-bottom:12px;'>CONSENSUS ESTIMATES (INTERIM)</h3>", unsafe_allow_html=True)
        metrics_box = st.empty()
        
    with col_chat:
        st.markdown("<h3 style='color:#FFFFFF; font-size:16px; margin-bottom:12px;'>LIVE MEETING TRANSCRIPT</h3>", unsafe_allow_html=True)
        chat_box = st.empty()
        st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)
        next_button_box = st.empty()
        
    # Execution callback routine to update Streamlit live
    # This acts as our reactive socket update!
    statuses = {a["id"]: "PENDING" for a in CORE_AGENTS}
    statuses["CEO"] = "PENDING"
    
    current_transcript = []
    current_metrics = {"opportunity_score": 0, "risk_mitigation_score": 0, "market_readiness": 0, "financial_feasibility": 0}
    
    def render_boardroom_state():
        # 1. Render Status Badges Grid
        status_html = "<div style='display:flex; flex-direction:column; gap:10px; background: rgba(22, 29, 36, 0.7); border:1px solid rgba(255,255,255,0.05); padding:16px; border-radius:16px;'>"
        for a in CORE_AGENTS:
            aid = a["id"]
            stat = statuses[aid]
            badge_class = "status-thinking" if stat == "THINKING" else "status-speaking" if stat == "SPEAKING" else "status-completed" if stat == "COMPLETED" else ""
            stat_text = stat if stat != "PENDING" else "Waiting..."
            status_html += f"""
            <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid rgba(255,255,255,0.03); padding-bottom:8px;">
                <span style="font-weight:600; font-size:12.5px; color:#FFFFFF;">{a['icon']} {a['name']}</span>
                <span class="status-badge {badge_class}" style="font-size:9.5px;">{stat_text}</span>
            </div>
            """
        # Add CEO status
        ceo_stat = statuses["CEO"]
        ceo_badge = "status-thinking" if ceo_stat == "THINKING" else "status-speaking" if ceo_stat == "SPEAKING" else "status-completed" if ceo_stat == "COMPLETED" else ""
        ceo_text = ceo_stat if ceo_stat != "PENDING" else "Waiting..."
        status_html += f"""
        <div style="display:flex; justify-content:space-between; align-items:center; padding-top:4px;">
            <span style="font-weight:700; font-size:12.5px; color:#FFD700;">🎯 Chief Executive Officer</span>
            <span class="status-badge {ceo_badge}" style="font-size:9.5px;">{ceo_text}</span>
        </div>
        """
        status_html += "</div>"
        status_box.markdown(clean_html(status_html), unsafe_allow_html=True)
        
        # 2. Render Interim Metrics Grid
        metrics_html = f"""
        <div style="display:grid; grid-template-columns: 1fr 1fr; gap:10px;">
            <div class="metric-container" style="background: rgba(22, 29, 36, 0.7); border-radius:12px; padding:12px; text-align:center;">
                <div class="metric-label" style="font-size:10px; color:#8C9BA5;">OPPORTUNITY</div>
                <div class="metric-value" style="font-size:24px; color:#00D4FF; font-weight:800; font-family:'Outfit';">{current_metrics['opportunity_score']}%</div>
            </div>
            <div class="metric-container" style="background: rgba(22, 29, 36, 0.7); border-radius:12px; padding:12px; text-align:center;">
                <div class="metric-label" style="font-size:10px; color:#8C9BA5;">RISK MITIGATION</div>
                <div class="metric-value" style="font-size:24px; color:#FF6B6B; font-weight:800; font-family:'Outfit';">{current_metrics['risk_mitigation_score']}%</div>
            </div>
            <div class="metric-container" style="background: rgba(22, 29, 36, 0.7); border-radius:12px; padding:12px; text-align:center;">
                <div class="metric-label" style="font-size:10px; color:#8C9BA5;">MARKET READINESS</div>
                <div class="metric-value" style="font-size:24px; color:#00FF88; font-weight:800; font-family:'Outfit';">{current_metrics['market_readiness']}%</div>
            </div>
            <div class="metric-container" style="background: rgba(22, 29, 36, 0.7); border-radius:12px; padding:12px; text-align:center;">
                <div class="metric-label" style="font-size:10px; color:#8C9BA5;">FINANCIAL FEASIBILITY</div>
                <div class="metric-value" style="font-size:24px; color:#FFB800; font-weight:800; font-family:'Outfit';">{current_metrics['financial_feasibility']}%</div>
            </div>
        </div>
        """
        metrics_box.markdown(clean_html(metrics_html), unsafe_allow_html=True)
        
        # 3. Render Chat Transcript Bubbles
        chat_html = "<div style='max-height: 420px; overflow-y: auto; display:flex; flex-direction:column; padding-right:10px;'>"
        if not current_transcript:
            chat_html += """
            <div style="background: rgba(22, 29, 36, 0.4); padding: 40px; border-radius:16px; border:1px dashed rgba(255,255,255,0.05); text-align:center; color:#505F6C; font-size:13px; font-style:italic;">
                🗣️ Establishing secure server link with executive LLM nodes...<br/>Board members are reviewing documents.
            </div>
            """
        else:
            for t in current_transcript:
                rec_badge_color = "#00FF88" if t['recommendation'] in ["YES", "ENTER", "ENTER MARKET"] else "#FF6B6B" if t['recommendation'] in ["NO", "REJECT", "REJECT EXPANSION"] else "#FFB800"
                chat_html += f"""
                <div class="chat-bubble" style="border-left: 3px solid {t['color']}; margin-bottom:12px; padding:12px 16px; background: rgba(22, 29, 36, 0.6); border-radius:12px;">
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
                        <span style="font-weight:700; font-size:12.5px; color:#FFFFFF; font-family:'Outfit';">{t['icon']} {t['name']}</span>
                        <span style="color:{rec_badge_color}; font-size:10px; font-weight:700; text-transform:uppercase;">{t['recommendation']} (Conf: {t['confidence']}%)</span>
                    </div>
                    <div style="font-size:12px; color:#D2DCE6; font-style:italic; line-height:1.45;">
                        "{t['dialogue']}"
                    </div>
                </div>
                """
        chat_html += "</div>"
        chat_box.markdown(clean_html(chat_html), unsafe_allow_html=True)

    # Initial Draw
    render_boardroom_state()
    
    # Progress callback function supplied to orchestrator
    def boardroom_callback(agent_id, phase, dialogue_msg=None, interim_consensus=None):
        if phase == "THINKING":
            statuses[agent_id] = "THINKING"
        elif phase == "COMPLETED":
            statuses[agent_id] = "COMPLETED"
            if dialogue_msg:
                current_transcript.append(dialogue_msg)
            if interim_consensus:
                for k, v in interim_consensus.items():
                    current_metrics[k] = v
        
        # Redraw
        render_boardroom_state()
        
    # Execute full boardroom logic sequentially
    with st.spinner("Conceiving boardroom debate..."):
        try:
            results = run_boardroom_session(
                company=st.session_state.company,
                market=st.session_state.market,
                budget=st.session_state.budget,
                timeline=st.session_state.timeline,
                question=st.session_state.question,
                progress_callback=boardroom_callback
            )
            
            # Save completed results and persist to disk
            st.session_state.results = results
            save_session(results)
            
            # Display Access Results Button dynamically
            st.success("✅ Virtual Executive Board meeting concluded successfully!")
            
            if next_button_box.button("ACCESS EXECUTIVE BRIEFING 📂", key="btn_view_results"):
                st.session_state.page = "results"
                st.rerun()
                
        except Exception as err:
            st.error(f"An unexpected error occurred during execution: {err}")
            if st.button("Back to Input Form", key="btn_err_back"):
                st.session_state.page = "input"
                st.rerun()

# ==========================================
# PAGE 4: RESULTS DASHBOARD
# ==========================================
elif st.session_state.page == "results":
    res = st.session_state.results
    if not res:
        st.warning("⚠️ No active boardroom session details found. Please convene the board first.")
        if st.button("New Session Form", key="btn_no_res_new"):
            st.session_state.page = "input"
            st.rerun()
    else:
        # Layout Results
        decision = res.get("ceo_decision", "DELAY ENTRY")
        confidence = res.get("ceo_confidence", 80)
        metrics = res.get("consensus_metrics", {})
        
        # Color code recommendation badge
        badge_color = "#00FF88" if "ENTER" in decision else "#FF6B6B" if "REJECT" in decision else "#FFB800"
        card_border_color = badge_color
        
        col_main, col_sidebar = st.columns([8, 4])
        
        with col_main:
            # High Impact Recommendation Card
            st.markdown(
                f"""
                <div class="glass-card" style="border: 2px solid {card_border_color}; background: rgba(22, 29, 36, 0.85); padding:30px; text-align:center;">
                    <span style="font-size: 11px; text-transform:uppercase; font-weight:700; color:#8C9BA5; letter-spacing:1px; display:block; margin-bottom:4px;">Master Executive Recommendation</span>
                    <h2 style="font-size: 32px; color: {badge_color}; font-family:'Outfit'; margin: 0 0 10px 0; text-transform:uppercase; letter-spacing: -0.5px;">
                        {decision}
                    </h2>
                    <div style="font-size: 15px; color:#FFFFFF; font-weight:500;">
                        Board Consensus Confidence: <strong style="color:{badge_color}; font-size:18px; font-family:'Outfit';">{confidence}%</strong>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            # 4 Key metrics columns
            met_col1, met_col2, met_col3, met_col4 = st.columns(4)
            with met_col1:
                render_metric_ring(metrics.get("opportunity_score", 0), "OPPORTUNITY", "TAM capacity & competitor gaps.")
            with met_col2:
                render_metric_ring(metrics.get("risk_mitigation_score", 0), "RISK MITIGATION", "Regulatory compliance & market safety.")
            with met_col3:
                render_metric_ring(metrics.get("market_readiness", 0), "MARKET READINESS", "Niche fit & incumbent friction.")
            with met_col4:
                render_metric_ring(metrics.get("financial_feasibility", 0), "FINANCIAL YIELD", "NPV returns & payback timeframe.")
                
            st.write("")
            
            # CEO Executive Rationale Card
            ceo_rationale_html = f"""
            <div style="font-size: 13.5px; line-height: 1.6; color: #D2DCE6;">
                {res.get('ceo_rationale', 'No rationale provided.')}
            </div>
            """
            render_glass_card("🎯 CEO EXECUTIVE RATIONALE", ceo_rationale_html, "#FFB800")
            
            # Action Buttons Row
            act_col1, act_col2, act_col3 = st.columns(3)
            
            with act_col1:
                # PDF report download
                with st.spinner("Compiling ReportLab PDF..."):
                    try:
                        pdf_data = generate_pdf_report(res)
                        filename = f"boardroom_briefing_{res['company'].replace(' ', '_').lower()}.pdf"
                        st.download_button(
                            label="DOWNLOAD EXECUTIVE PDF 📥",
                            data=pdf_data,
                            file_name=filename,
                            mime="application/pdf",
                            key="btn_pdf_download"
                        )
                    except Exception as pdf_err:
                        st.error(f"Error compiling PDF: {pdf_err}")
            
            with act_col2:
                # Replay boardroom execution page
                if st.button("REPLAY MEETING SIMULATION 🔄", key="btn_replay_meeting"):
                    st.session_state.page = "execution"
                    st.rerun()
                    
            with act_col3:
                # Return to Form
                if st.button("CONVENE NEW BOARD 🏢", key="btn_new_meeting"):
                    st.session_state.page = "input"
                    st.session_state.results = None
                    st.rerun()
                    
        with col_sidebar:
            st.markdown("<h3 style='color:#00D4FF; font-size:16px; margin-bottom:12px; font-family:Outfit;'>BOARD DEBATE AUDITS</h3>", unsafe_allow_html=True)
            
            # Collapsible or scrolling view of all individual agent votes
            for t in res.get("transcript", []):
                aid = t.get("agent_id")
                if aid == "CEO":
                    continue # Exclude CEO since already highlighted
                
                # Render standard agent vote cards in a clean single-column scrolling panel
                render_agent_vote_card(
                    agent_name=t.get("name"),
                    role=t.get("icon") + " " + CORE_AGENTS[[a["id"] for a in CORE_AGENTS].index(aid)]["name"].split()[-1],
                    vote=t.get("recommendation"),
                    confidence=t.get("confidence"),
                    analysis=t.get("analysis"),
                    color=t.get("color")
                )
                st.write("")
                
        # Full spoken transcript in a collapsible accordion at bottom
        with st.expander("🗣️ VIEW BOARDROOM MEETING CHAT TRANSCRIPT"):
            for t in res.get("transcript", []):
                render_chat_bubble(
                    name=t.get("name"),
                    icon=t.get("icon"),
                    dialogue=t.get("dialogue"),
                    color=t.get("color")
                )

# Master Page Footer
render_footer()
