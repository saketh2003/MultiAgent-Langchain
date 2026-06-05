import streamlit as st
import time
from src.Agents.agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ResearchAgent",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Geist+Mono:wght@300;400;500&family=Geist:wght@300;400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Geist', sans-serif !important;
    color: #e2e8f0 !important;
}
.stApp {
    background: #0b0e14 !important;
    background-image:
        radial-gradient(ellipse 80% 50% at 50% -10%, rgba(99,179,237,0.08), transparent 60%),
        radial-gradient(ellipse 55% 40% at 92% 85%,  rgba(159,122,234,0.06), transparent 50%) !important;
}
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2.5rem 3rem 5rem !important; max-width: 1140px !important; }
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: #0b0e14; }
::-webkit-scrollbar-thumb { background: #4a5568; border-radius: 2px; }

/* ── Site header ── */
.ra-header {
    display: flex; align-items: center; gap: 0.9rem;
    padding-bottom: 1.4rem; margin-bottom: 2.2rem;
    border-bottom: 1px solid rgba(255,255,255,0.07);
}
.ra-logo {
    width: 34px; height: 34px; border-radius: 8px;
    background: linear-gradient(135deg, #63b3ed, #9f7aea);
    display: flex; align-items: center; justify-content: center;
    font-size: 0.9rem; color: #0b0e14; font-weight: 700; flex-shrink: 0;
    box-shadow: 0 0 14px rgba(99,179,237,0.25);
}
.ra-sitename {
    font-family: 'Instrument Serif', serif;
    font-size: 1.15rem; color: #f7fafc;
}
.ra-version {
    margin-left: auto;
    font-family: 'Geist Mono', monospace; font-size: 0.6rem;
    letter-spacing: 0.14em; text-transform: uppercase;
    color: #4a5568; border: 1px solid rgba(255,255,255,0.07);
    padding: 0.15rem 0.5rem; border-radius: 4px;
}

/* ── Hero ── */
.ra-hero { margin-bottom: 2rem; }
.ra-hero-eyebrow {
    font-family: 'Geist Mono', monospace; font-size: 0.62rem;
    letter-spacing: 0.2em; text-transform: uppercase; color: #63b3ed;
    margin-bottom: 0.7rem; opacity: 0.8;
}
.ra-hero h1 {
    font-family: 'Instrument Serif', serif; font-style: italic;
    font-weight: 400; font-size: clamp(2rem, 4.5vw, 3.5rem);
    line-height: 1.05; color: #f7fafc; letter-spacing: -0.025em;
    margin: 0 0 0.65rem;
}
.ra-hero h1 em {
    font-style: normal;
    background: linear-gradient(110deg, #63b3ed, #9f7aea);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
.ra-hero p {
    font-size: 0.9rem; color: #718096; font-weight: 300;
    max-width: 430px; line-height: 1.72;
}

/* ── Divider ── */
.ra-divider {
    height: 1px; margin: 1.8rem 0;
    background: linear-gradient(90deg, transparent, rgba(99,179,237,0.2), transparent);
}

/* ── Column label ── */
.ra-col-label {
    font-family: 'Geist Mono', monospace; font-size: 0.6rem;
    letter-spacing: 0.18em; text-transform: uppercase; color: #4a5568;
    margin-bottom: 0.75rem; display: flex; align-items: center; gap: 0.5rem;
}
.ra-col-label::after { content: ''; flex: 1; height: 1px; background: rgba(255,255,255,0.07); }

/* ── Input overrides ── */
.stTextInput > div > div > input {
    background: #161b28 !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 10px !important; color: #e2e8f0 !important;
    font-family: 'Geist', sans-serif !important; font-size: 0.94rem !important;
    padding: 0.8rem 1rem !important; caret-color: #63b3ed !important;
    transition: border-color 0.18s, box-shadow 0.18s !important;
}
.stTextInput > div > div > input::placeholder { color: #4a5568 !important; }
.stTextInput > div > div > input:focus {
    border-color: rgba(99,179,237,0.55) !important;
    box-shadow: 0 0 0 3px rgba(99,179,237,0.1) !important;
}
.stTextInput > label {
    font-family: 'Geist Mono', monospace !important; font-size: 0.62rem !important;
    letter-spacing: 0.16em !important; text-transform: uppercase !important;
    color: #718096 !important; font-weight: 400 !important;
}

/* ── Button ── */
.stButton > button {
    background: #63b3ed !important; color: #0b0e14 !important;
    font-family: 'Geist', sans-serif !important; font-weight: 600 !important;
    font-size: 0.875rem !important; border: none !important;
    border-radius: 10px !important; padding: 0.78rem 2rem !important;
    width: 100% !important; margin-top: 0.7rem !important;
    transition: all 0.15s ease !important; cursor: pointer !important;
}
.stButton > button:hover {
    background: #90cdf4 !important;
    box-shadow: 0 4px 18px rgba(99,179,237,0.3) !important;
    transform: translateY(-1px) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ── Example pills ── */
.ra-pills {
    display: flex; flex-wrap: wrap; align-items: center;
    gap: 0.4rem; margin-top: 0.85rem;
}
.ra-pill-label {
    font-family: 'Geist Mono', monospace; font-size: 0.58rem;
    color: #4a5568; letter-spacing: 0.15em; text-transform: uppercase;
}
.ra-pill {
    background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.08);
    border-radius: 100px; padding: 0.22rem 0.78rem;
    font-size: 0.71rem; color: #718096;
}

/* ── Pipeline step cards ── */
.ra-step {
    background: #111520; border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px; padding: 0.9rem 1.1rem;
    display: flex; align-items: center; gap: 0.8rem;
    margin-bottom: 0; transition: all 0.2s ease;
}
.ra-step.st-running {
    border-color: rgba(99,179,237,0.42);
    background: linear-gradient(90deg, rgba(99,179,237,0.06), #111520);
}
.ra-step.st-done {
    border-color: rgba(72,187,120,0.32);
    background: linear-gradient(90deg, rgba(72,187,120,0.05), #111520);
}
.ra-step-icon {
    width: 30px; height: 30px; border-radius: 7px; flex-shrink: 0;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.78rem; background: #161b28;
    border: 1px solid rgba(255,255,255,0.07);
}
.ra-step.st-running .ra-step-icon {
    background: rgba(99,179,237,0.12); border-color: rgba(99,179,237,0.35);
    animation: icon-pulse 1.9s ease-in-out infinite;
}
.ra-step.st-done .ra-step-icon {
    background: rgba(72,187,120,0.1); border-color: rgba(72,187,120,0.3);
}
@keyframes icon-pulse {
    0%,100% { box-shadow: 0 0 0 0 rgba(99,179,237,0.35); }
    50%      { box-shadow: 0 0 0 5px rgba(99,179,237,0); }
}
.ra-step-body { flex: 1; min-width: 0; }
.ra-step-name {
    font-size: 0.83rem; font-weight: 500; color: #e2e8f0; margin-bottom: 0.1rem;
}
.ra-step-desc { font-size: 0.7rem; color: #4a5568; font-weight: 300; }
.ra-step.st-running .ra-step-name { color: #63b3ed; }
.ra-step.st-done    .ra-step-name { color: #f7fafc; }
.ra-badge {
    font-family: 'Geist Mono', monospace; font-size: 0.56rem;
    letter-spacing: 0.1em; text-transform: uppercase;
    padding: 0.16rem 0.46rem; border-radius: 100px; flex-shrink: 0;
}
.ra-badge.bw { background: rgba(255,255,255,0.04); color: #4a5568; border: 1px solid rgba(255,255,255,0.07); }
.ra-badge.br { background: rgba(99,179,237,0.12); color: #63b3ed; border: 1px solid rgba(99,179,237,0.25); animation: blink 1.4s ease-in-out infinite; }
.ra-badge.bd { background: rgba(72,187,120,0.1);  color: #48bb78; border: 1px solid rgba(72,187,120,0.25); }
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:0.5} }
.ra-connector { width: 1px; height: 10px; background: rgba(255,255,255,0.07); margin: 0 auto; }

/* ── Section label ── */
.ra-section {
    font-family: 'Instrument Serif', serif; font-size: 1.4rem; font-style: italic;
    color: #f7fafc; margin: 2rem 0 1rem; letter-spacing: -0.02em;
    display: flex; align-items: baseline; gap: 0.6rem;
}
.ra-section::after { content:''; flex:1; height:1px; background:rgba(255,255,255,0.07); margin-bottom:0.12rem; }

/* ── Raw output inside expanders ── */
.ra-raw {
    background: #161b28; border-radius: 10px; padding: 0.95rem 1.1rem;
    font-size: 0.78rem; line-height: 1.75; color: #718096;
    font-family: 'Geist Mono', monospace; white-space: pre-wrap;
    max-height: 260px; overflow-y: auto; margin: 0.5rem 0;
}

/* ── Result panels ── */
.ra-report {
    background: #111520; border: 1px solid rgba(99,179,237,0.2);
    border-radius: 18px; padding: 1.7rem 1.9rem; margin-bottom: 0.9rem;
    position: relative; overflow: hidden;
}
.ra-report::before {
    content:''; position:absolute; top:0;left:0;right:0; height:2px;
    background: linear-gradient(90deg, #63b3ed, #9f7aea);
}
.ra-critic {
    background: #111520; border: 1px solid rgba(72,187,120,0.2);
    border-radius: 18px; padding: 1.7rem 1.9rem;
    position: relative; overflow: hidden;
}
.ra-critic::before {
    content:''; position:absolute; top:0;left:0;right:0; height:2px;
    background: linear-gradient(90deg, #48bb78, #68d391);
}
.ra-panel-label {
    font-family: 'Geist Mono', monospace; font-size: 0.6rem;
    letter-spacing: 0.18em; text-transform: uppercase;
    margin-bottom: 1.1rem; padding-bottom: 0.7rem;
    display: flex; align-items: center; gap: 0.5rem;
}
.ra-panel-label.blue  { color: #63b3ed; border-bottom: 1px solid rgba(99,179,237,0.15); }
.ra-panel-label.green { color: #48bb78; border-bottom: 1px solid rgba(72,187,120,0.15); }
/* Markdown typography inside result panels */
.ra-report h1,.ra-report h2,.ra-report h3,
.ra-critic  h1,.ra-critic  h2,.ra-critic  h3 {
    font-family: 'Instrument Serif', serif; font-weight: 400;
    letter-spacing: -0.02em; color: #f7fafc;
}
.ra-report h2,.ra-critic h2 { font-size: 1.2rem; margin: 1rem 0 0.4rem; }
.ra-report h3,.ra-critic h3 { font-size: 1rem;   margin: 0.8rem 0 0.3rem; }
.ra-report p,.ra-critic p   { font-size: 0.88rem; line-height: 1.8; color: #cbd5e0; margin-bottom: 0.7rem; }
.ra-report ul,.ra-report ol,
.ra-critic  ul,.ra-critic  ol { padding-left: 1.2rem; font-size: 0.88rem; line-height: 1.8; color: #a0aec0; margin-bottom: 0.65rem; }
.ra-report li,.ra-critic li { margin-bottom: 0.24rem; }
.ra-report strong,.ra-critic strong { color: #e2e8f0; font-weight: 600; }
.ra-report code,.ra-critic code {
    font-family: 'Geist Mono', monospace; font-size: 0.76rem;
    background: #161b28; padding: 0.1rem 0.34rem; border-radius: 4px; color: #63b3ed;
}

/* ── Download button ── */
.stDownloadButton > button {
    background: transparent !important; border: 1px solid rgba(255,255,255,0.09) !important;
    border-radius: 10px !important; color: #718096 !important;
    font-family: 'Geist Mono', monospace !important; font-size: 0.65rem !important;
    letter-spacing: 0.1em !important; text-transform: uppercase !important;
    padding: 0.55rem 1.2rem !important; width: auto !important;
    margin-bottom: 0.9rem !important; transition: all 0.15s !important;
}
.stDownloadButton > button:hover {
    border-color: rgba(99,179,237,0.4) !important;
    color: #63b3ed !important; background: rgba(99,179,237,0.05) !important;
}

/* ── Spinner / alert / expander ── */
.stSpinner > div { color: #63b3ed !important; }
.stAlert {
    background: rgba(246,173,85,0.07) !important;
    border: 1px solid rgba(246,173,85,0.25) !important;
    border-radius: 10px !important; color: #f6ad55 !important; font-size: 0.84rem !important;
}
details {
    background: #111520 !important; border: 1px solid rgba(255,255,255,0.07) !important;
    border-radius: 14px !important; overflow: hidden; margin-bottom: 0.6rem;
}
details summary {
    font-family: 'Geist Mono', monospace !important; font-size: 0.67rem !important;
    color: #718096 !important; letter-spacing: 0.12em !important;
    text-transform: uppercase; padding: 0.78rem 1rem !important; cursor: pointer !important;
}
details[open] summary { border-bottom: 1px solid rgba(255,255,255,0.07); }

/* ── Footer ── */
.ra-footer {
    margin-top: 3.5rem; padding-top: 1.2rem;
    border-top: 1px solid rgba(255,255,255,0.07);
    display: flex; align-items: center; justify-content: space-between;
}
.ra-footer-text { font-family: 'Geist Mono', monospace; font-size: 0.59rem; color: #4a5568; letter-spacing: 0.1em; }
.ra-dots { display: flex; gap: 4px; }
.ra-dot  { width: 4px; height: 4px; border-radius: 50%; background: rgba(255,255,255,0.07); }
.ra-dot:first-child { background: #63b3ed; opacity: 0.4; }
</style>
""", unsafe_allow_html=True)


# ── Session state ─────────────────────────────────────────────────────────────
for key in ("results", "running", "done"):
    if key not in st.session_state:
        st.session_state[key] = {} if key == "results" else False


# ── Helper: self-contained step card (same pattern as working original) ───────
def step_card(num, title, state, desc=""):
    icon_map  = {"waiting": num, "running": num, "done": "✓"}
    cls_map   = {"waiting": "", "running": "st-running", "done": "st-done"}
    badge_cls = {"waiting": "bw", "running": "br", "done": "bd"}
    badge_txt = {"waiting": "Waiting", "running": "● Running", "done": "✓ Done"}

    icon  = icon_map[state]
    cls   = cls_map[state]
    bcls  = badge_cls[state]
    btxt  = badge_txt[state]
    desc_html = f'<div class="ra-step-desc">{desc}</div>' if desc else ""

    st.markdown(f"""
<div class="ra-step {cls}">
    <div class="ra-step-icon">{icon}</div>
    <div class="ra-step-body">
        <div class="ra-step-name">{title}</div>
        {desc_html}
    </div>
    <span class="ra-badge {bcls}">{btxt}</span>
</div>""", unsafe_allow_html=True)


def connector():
    st.markdown('<div class="ra-connector"></div>', unsafe_allow_html=True)


# ── Step state helper ─────────────────────────────────────────────────────────
def get_step_state(step):
    r     = st.session_state.results
    steps = ["search", "reader", "writer", "critic"]
    if not r and not st.session_state.running:
        return "waiting"
    if step in r:
        return "done"
    if st.session_state.running:
        for k in steps:
            if k not in r:
                return "running" if k == step else "waiting"
    return "waiting"


# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="ra-header">
    <div class="ra-logo">◈</div>
    <span class="ra-sitename">ResearchAgent</span>
    <span class="ra-version">Multi-Agent · LangChain</span>
</div>""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="ra-hero">
    <div class="ra-hero-eyebrow">Multi-Agent AI System</div>
    <h1>Research anything,<br><em>deeply.</em></h1>
    <p>Four specialized agents collaborate — searching, scraping, writing, and critiquing — to deliver a polished report on any topic.</p>
</div>
<div class="ra-divider"></div>""", unsafe_allow_html=True)


# ── Layout ────────────────────────────────────────────────────────────────────
col_left, _gap, col_right = st.columns([5, 0.4, 4])

with col_left:
    st.markdown('<div class="ra-col-label">Query</div>', unsafe_allow_html=True)
    topic   = st.text_input("Research Topic", placeholder="e.g. Roadmap for AGI in the next 5 years", key="topic_input")
    run_btn = st.button("⚡ Run Research Pipeline", use_container_width=True)
    st.markdown("""
<div class="ra-pills">
    <span class="ra-pill-label">Try →</span>
    <span class="ra-pill">Future of LLMs in Tech</span>
    <span class="ra-pill">AI Agents in 2026</span>
    <span class="ra-pill">AGI Roadmap</span>
</div>""", unsafe_allow_html=True)

with col_right:
    st.markdown('<div class="ra-col-label">Pipeline</div>', unsafe_allow_html=True)
    step_card("01", "Search Agent",  get_step_state("search"), "Gathers recent web information")
    connector()
    step_card("02", "Reader Agent",  get_step_state("reader"), "Scrapes & extracts deep content")
    connector()
    step_card("03", "Writer Chain",  get_step_state("writer"), "Drafts the full research report")
    connector()
    step_card("04", "Critic Chain",  get_step_state("critic"), "Reviews & scores the report")


# ── Trigger ───────────────────────────────────────────────────────────────────
if run_btn:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
    else:
        st.session_state.results = {}
        st.session_state.running = True
        st.session_state.done    = False
        st.rerun()


# ── Pipeline execution ────────────────────────────────────────────────────────
if st.session_state.running and not st.session_state.done:

    results   = {}
    topic_val = st.session_state.topic_input

    with st.spinner("🔍 Search Agent is working…"):
        sr = build_search_agent().invoke({
            "messages": [("user", f"Find recent, reliable and detailed information about: {topic_val}")]
        })
        results["search"] = sr["messages"][-1].content
        st.session_state.results = dict(results)

    with st.spinner("📄 Reader Agent is scraping top resources…"):
        rr = build_reader_agent().invoke({
            "messages": [(
                "user",
                f"Based on the following search results about '{topic_val}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{results['search'][:800]}"
            )]
        })
        results["reader"] = rr["messages"][-1].content
        st.session_state.results = dict(results)

    with st.spinner("✍️ Writer is drafting the report…"):
        results["writer"] = writer_chain.invoke({
            "topic":    topic_val,
            "research": f"SEARCH RESULTS:\n{results['search']}\n\nDETAILED SCRAPED CONTENT:\n{results['reader']}",
        })
        st.session_state.results = dict(results)

    with st.spinner("🧐 Critic is reviewing the report…"):
        results["critic"] = critic_chain.invoke({"report": results["writer"]})
        st.session_state.results = dict(results)

    st.session_state.running = False
    st.session_state.done    = True
    st.rerun()


# ── Results ───────────────────────────────────────────────────────────────────
r = st.session_state.results

if r:
    st.markdown('<div class="ra-divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="ra-section">Results</div>', unsafe_allow_html=True)

    if "search" in r:
        with st.expander("🔍 Search Agent — raw output", expanded=False):
            st.markdown(f'<div class="ra-raw">{r["search"]}</div>', unsafe_allow_html=True)

    if "reader" in r:
        with st.expander("📄 Reader Agent — raw output", expanded=False):
            st.markdown(f'<div class="ra-raw">{r["reader"]}</div>', unsafe_allow_html=True)

    if "writer" in r:
        st.markdown(f"""
<div class="ra-report">
    <div class="ra-panel-label blue">📝 &nbsp;Final Research Report</div>
    {r["writer"]}
</div>""", unsafe_allow_html=True)
        st.download_button(
            "⬇ Download Report (.md)",
            data=r["writer"],
            file_name=f"research_report_{int(time.time())}.md",
            mime="text/markdown",
        )

    if "critic" in r:
        st.markdown(f"""
<div class="ra-critic">
    <div class="ra-panel-label green">🧐 &nbsp;Critic Feedback</div>
    {r["critic"]}
</div>""", unsafe_allow_html=True)


# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="ra-footer">
    <span class="ra-footer-text">ResearchAgent &nbsp;·&nbsp; LangChain multi-agent pipeline &nbsp;·&nbsp; Streamlit</span>
    <div class="ra-dots"><div class="ra-dot"></div><div class="ra-dot"></div><div class="ra-dot"></div></div>
</div>""", unsafe_allow_html=True)