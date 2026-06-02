import streamlit as st

def clean_html(html_str):
    """Strips leading and trailing whitespace from each line of an HTML block to prevent Markdown parsing issues in Streamlit."""
    if not html_str:
        return ""
    return "\n".join([line.strip() for line in html_str.split("\n")])

def render_header():
    """Renders the executive boardroom header banner."""
    st.markdown(
        clean_html("""
        <div style="text-align: center; padding: 20px 0 10px 0;">
            <h1 style="font-size: 46px; margin-bottom: 0px; letter-spacing: -0.5px;">
                🏢 <span class="gradient-text">BOARDROOM AI</span>
            </h1>
            <p style="font-size: 16px; color: #8C9BA5; font-weight: 500; margin-top: 5px; text-transform: uppercase; letter-spacing: 2px;">
                Virtual Executive Decision Engine
            </p>
        </div>
        """),
        unsafe_allow_html=True
    )

def render_footer():
    """Renders a simple, clean copyright block."""
    st.markdown(
        clean_html("""
        <div style="text-align: center; padding: 30px 0 10px 0; font-size: 11px; color: #505F6C; letter-spacing: 0.5px;">
            BOARDROOM AI © 2026 • BUILT SECURELY WITH PYTHON & STREAMLIT
        </div>
        """),
        unsafe_allow_html=True
    )

def render_glass_card(title, content_html, color="#00D4FF"):
    """Renders a generic glassmorphic card with a title and HTML content."""
    st.markdown(
        clean_html(f"""
        <div class="glass-card" style="border-left: 4px solid {color};">
            <h3 style="color: {color}; margin-top: 0; margin-bottom: 12px; font-size: 18px;">{title}</h3>
            <div>{content_html}</div>
        </div>
        """),
        unsafe_allow_html=True
    )

def render_chat_bubble(name, icon, dialogue, color="#00D4FF"):
    """Renders a dialogue chat bubble representing a board member's spoken opinion."""
    st.markdown(
        clean_html(f"""
        <div class="chat-bubble" style="border-left: 4px solid {color};">
            <div style="display: flex; align-items: center; margin-bottom: 6px;">
                <span style="font-size: 20px; margin-right: 8px;">{icon}</span>
                <span style="font-weight: 700; color: #FFFFFF; font-size: 14px; font-family: 'Outfit';">{name}</span>
                <span style="margin-left: auto; font-size: 10px; color: #505F6C; text-transform: uppercase; font-weight: 700; letter-spacing: 0.5px;">Board Member</span>
            </div>
            <div style="font-size: 13.5px; line-height: 1.5; color: #E0E0E0; font-style: italic;">
                "{dialogue}"
            </div>
        </div>
        """),
        unsafe_allow_html=True
    )

def render_metric_ring(value, label, description=""):
    """Renders a styled metric container with custom label and info tooltips."""
    st.markdown(
        clean_html(f"""
        <div class="metric-container">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}%</div>
            <div style="font-size: 10.5px; color: #505F6C; line-height: 1.3; margin-top: 4px;">{description}</div>
        </div>
        """),
        unsafe_allow_html=True
    )

def render_agent_vote_card(agent_name, role, vote, confidence, analysis, color="#00D4FF"):
    """Renders a detailed card for an agent's individual vote, confidence, and analysis."""
    vote_color_map = {
        "YES": "#00FF88",     # Green
        "ENTER": "#00FF88",
        "ENTER MARKET": "#00FF88",
        "NO": "#FF6B6B",      # Red
        "REJECT": "#FF6B6B",
        "REJECT EXPANSION": "#FF6B6B",
        "MAYBE": "#FFB800",   # Gold
        "DELAY": "#FFB800",
        "DELAY ENTRY": "#FFB800"
    }
    
    vote_display_map = {
        "YES": "VOTE: YES",
        "NO": "VOTE: NO",
        "MAYBE": "VOTE: ABSTAIN / MAYBE",
        "ENTER MARKET": "DECISION: ENTER MARKET",
        "REJECT EXPANSION": "DECISION: REJECT",
        "DELAY ENTRY": "DECISION: DELAY ENTRY"
    }
    
    text_color = vote_color_map.get(vote, "#E0E0E0")
    vote_text = vote_display_map.get(vote, f"VOTE: {vote}")
    
    st.markdown(
        clean_html(f"""
        <div class="glass-card" style="border-top: 3px solid {color}; padding: 20px; height: 100%;">
            <div style="display: flex; align-items: flex-start; justify-content: space-between; margin-bottom: 10px;">
                <div>
                    <h4 style="margin: 0; color: #FFFFFF; font-size: 16px;">{agent_name}</h4>
                    <span style="font-size: 11px; color: #8C9BA5; text-transform: uppercase; font-weight: 500;">{role}</span>
                </div>
                <div style="text-align: right;">
                    <span style="color: {text_color}; font-weight: 800; font-size: 13px; text-transform: uppercase; letter-spacing: 0.5px; display: block;">{vote_text}</span>
                    <span style="font-size: 10px; color: #8C9BA5;">Conf: {confidence}%</span>
                </div>
            </div>
            <div style="font-size: 12.5px; line-height: 1.45; color: #C2C9D0; border-top: 1px solid rgba(255,255,255,0.05); padding-top: 8px;">
                {analysis}
            </div>
        </div>
        """),
        unsafe_allow_html=True
    )
