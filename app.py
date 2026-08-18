import json
import textwrap
import streamlit as st
from ai_engine import get_recommendation

# -----------------------------------------------------------------------------
# Page Configuration & Custom Styling
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Reel Interest Recommender",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for crisp card layout, category badges, and phone-styled Reel mockup
st.markdown(
    textwrap.dedent("""
    <style>
    /* Main container styling */
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 3rem;
        max-width: 1200px;
    }
    
    /* Header Section */
    .app-header {
        border-bottom: 2px solid #e2e8f0;
        padding-bottom: 0.75rem;
        margin-bottom: 1.25rem;
    }
    .app-title {
        font-size: 2rem;
        font-weight: 700;
        color: #0f172a;
        margin-bottom: 0.25rem;
    }
    .app-subtitle {
        font-size: 0.95rem;
        color: #64748b;
        margin: 0;
    }

    /* Preset bar */
    .preset-container {
        background-color: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 10px;
        padding: 0.75rem 1rem;
        margin-bottom: 1.25rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }

    /* Phone-style Reel Card (Left Column) */
    .reel-phone-frame {
        max-width: 400px;
        margin: 0 auto 1.25rem auto;
        background: #0f172a;
        border: 2px solid #334155;
        border-radius: 20px;
        overflow: hidden;
        box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.2), 0 8px 10px -6px rgba(15, 23, 42, 0.15);
    }
    .reel-video-container {
        background: linear-gradient(180deg, #1e293b 0%, #0f172a 60%, #020617 100%);
        min-height: 360px;
        padding: 1.25rem;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        position: relative;
    }
    .reel-header-overlay {
        display: flex;
        justify-content: space-between;
        align-items: center;
        z-index: 2;
    }
    .reel-step-tag {
        background-color: rgba(241, 245, 249, 0.95);
        color: #0f172a;
        font-size: 0.75rem;
        font-weight: 700;
        padding: 0.25rem 0.6rem;
        border-radius: 6px;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    .reel-hint-tag {
        background-color: rgba(14, 165, 233, 0.2);
        color: #38bdf8;
        border: 1px solid rgba(56, 189, 248, 0.35);
        font-size: 0.75rem;
        font-weight: 600;
        padding: 0.25rem 0.6rem;
        border-radius: 6px;
    }
    .reel-center-play {
        display: flex;
        justify-content: center;
        align-items: center;
        margin: 1.25rem 0;
    }
    .reel-play-btn {
        width: 52px;
        height: 52px;
        background: rgba(255, 255, 255, 0.15);
        border: 2px solid rgba(255, 255, 255, 0.4);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #ffffff;
        font-size: 1.25rem;
        padding-left: 3px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.35);
    }
    .reel-bottom-info {
        z-index: 2;
    }
    .reel-video-title {
        font-size: 1.12rem;
        font-weight: 700;
        color: #f8fafc;
        margin-bottom: 0.5rem;
        line-height: 1.35;
        text-shadow: 0 1px 2px rgba(0, 0, 0, 0.5);
    }
    .reel-caption-overlay {
        font-size: 0.86rem;
        color: #cbd5e1;
        line-height: 1.45;
        background: rgba(15, 23, 42, 0.75);
        border-left: 3px solid #38bdf8;
        padding: 0.65rem 0.85rem;
        border-radius: 0 6px 6px 0;
    }

    /* AI Recommendation Card (Right Column) */
    .ai-card {
        background-color: #ffffff;
        border: 1px solid #cbd5e1;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.07);
        margin-bottom: 1.5rem;
    }
    .ai-card-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 0.85rem;
        padding-bottom: 0.75rem;
        border-bottom: 1px solid #f1f5f9;
    }
    .ai-badge-group {
        display: flex;
        gap: 0.4rem;
        flex-wrap: wrap;
    }
    .badge {
        font-size: 0.72rem;
        font-weight: 700;
        padding: 0.28rem 0.65rem;
        border-radius: 9999px;
        text-transform: uppercase;
        letter-spacing: 0.03em;
    }
    .badge-confidence-high { background-color: #dcfce7; color: #15803d; border: 1px solid #86efac; }
    .badge-confidence-medium { background-color: #fef3c7; color: #b45309; border: 1px solid #fde68a; }
    .badge-confidence-low { background-color: #f1f5f9; color: #64748b; border: 1px solid #cbd5e1; }
    
    /* Category Distinct Color Badges */
    .badge-cat-ai { background-color: #ede9fe; color: #6d28d9; border: 1px solid #ddd6fe; }
    .badge-cat-dsa { background-color: #ccfbf1; color: #0f766e; border: 1px solid #99f6e4; }
    .badge-cat-java { background-color: #fef3c7; color: #b45309; border: 1px solid #fde68a; }
    .badge-cat-hld { background-color: #e0e7ff; color: #4338ca; border: 1px solid #c7d2fe; }
    .badge-cat-cybersecurity { background-color: #ffe4e6; color: #be123c; border: 1px solid #fecdd3; }
    .badge-cat-cloud { background-color: #e0f2fe; color: #0369a1; border: 1px solid #bae6fd; }
    .badge-cat-hardware { background-color: #f1f5f9; color: #334155; border: 1px solid #cbd5e1; }
    .badge-cat-career { background-color: #dcfce7; color: #15803d; border: 1px solid #86efac; }
    .badge-cat-other { background-color: #fae8ff; color: #86198f; border: 1px solid #f5d0fe; }

    .badge-difficulty { background-color: #f3e8ff; color: #7e22ce; border: 1px solid #e9d5ff; }

    .field-label {
        font-size: 0.73rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #64748b;
        margin-top: 0.85rem;
        margin-bottom: 0.25rem;
    }
    .field-value-primary {
        font-size: 1.12rem;
        font-weight: 700;
        color: #1e293b;
        margin-bottom: 0.4rem;
    }
    .field-value-text {
        font-size: 0.92rem;
        color: #334155;
        line-height: 1.5;
        margin-bottom: 0.75rem;
    }
    .rec-highlight {
        background-color: #eff6ff;
        border: 1px solid #bfdbfe;
        border-radius: 8px;
        padding: 1rem;
        margin-top: 0.85rem;
    }

    .creator-pill {
        display: inline-block;
        background: #ffffff;
        border: 1px solid #bfdbfe;
        color: #1e40af;
        font-size: 0.82rem;
        font-weight: 600;
        padding: 0.25rem 0.65rem;
        border-radius: 6px;
        margin-right: 0.4rem;
        margin-top: 0.35rem;
    }

    /* Reasoning Trail Timeline */
    .trail-container {
        background-color: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 1.5rem;
        margin-top: 1rem;
    }
    .trail-table {
        width: 100%;
        border-collapse: collapse;
        margin-top: 0.75rem;
    }
    .trail-table th {
        text-align: left;
        padding: 0.6rem 0.75rem;
        font-size: 0.78rem;
        color: #64748b;
        text-transform: uppercase;
        border-bottom: 2px solid #e2e8f0;
    }
    .trail-table td {
        padding: 0.75rem;
        font-size: 0.88rem;
        color: #1e293b;
        border-bottom: 1px solid #f1f5f9;
    }
    .trail-table tr:last-child td {
        border-bottom: none;
    }
    
    /* Empty state card */
    .empty-card {
        background-color: #f8fafc;
        border: 2px dashed #cbd5e1;
        border-radius: 12px;
        padding: 2.5rem 1.5rem;
        text-align: center;
        color: #64748b;
    }
    </style>
    """),
    unsafe_allow_html=True
)

# -----------------------------------------------------------------------------
# Data Loading & Session State Setup
# -----------------------------------------------------------------------------
@st.cache_data
def load_datasets():
    with open("data/input_reels.json", "r", encoding="utf-8") as f:
        input_reels = json.load(f)
    with open("data/recommendation_pool.json", "r", encoding="utf-8") as f:
        recommendation_pool = json.load(f)
    return input_reels, recommendation_pool

try:
    input_reels, recommendation_pool = load_datasets()
except Exception as e:
    st.error(f"Error loading datasets: {e}")
    st.stop()

# Helper function to get category CSS badge class
def get_category_badge_class(category_name: str) -> str:
    cat_clean = str(category_name).strip().lower().replace(" ", "")
    mapping = {
        "ai": "badge-cat-ai",
        "dsa": "badge-cat-dsa",
        "java": "badge-cat-java",
        "hld": "badge-cat-hld",
        "cybersecurity": "badge-cat-cybersecurity",
        "cloud": "badge-cat-cloud",
        "hardware": "badge-cat-hardware",
        "career": "badge-cat-career",
        "other": "badge-cat-other"
    }
    return mapping.get(cat_clean, "badge-cat-other")

# Initialize session state keys
if "watch_history" not in st.session_state:
    st.session_state.watch_history = []
if "results" not in st.session_state:
    st.session_state.results = []
if "selected_reel_id" not in st.session_state:
    st.session_state.selected_reel_id = input_reels[0]["id"] if input_reels else None

total_reels = len(input_reels)
watched_ids = [w["id"] for w in st.session_state.watch_history]
unwatched_reels = [r for r in input_reels if r["id"] not in watched_ids]

# -----------------------------------------------------------------------------
# Header & Presets Bar
# -----------------------------------------------------------------------------
st.markdown(
    textwrap.dedent("""
    <div class="app-header">
        <div class="app-title">🎯 Reel Interest Recommender</div>
        <p class="app-subtitle">
            Inferring student technical interests from scrolling behavior across time — with anti-trap guardrails, diversity guards, and creator recommendations.
        </p>
    </div>
    """),
    unsafe_allow_html=True
)

# Preset Demo Controls Bar
preset_col1, preset_col2, preset_col3, preset_col4 = st.columns([1.2, 1.2, 1.6, 0.8])

with preset_col1:
    if st.button("⚡ Run Trap Scenario", help="Simulates the 4-reel SWE career trap sequence (Java meme -> SWE life -> Interview -> Laptop)", use_container_width=True):
        # Match trap reels by theme/content
        trap_reels = []
        for r in input_reels:
            text = (r.get("title", "") + " " + r.get("caption", "") + " " + r.get("category_hint", "")).lower()
            if any(k in text for k in ["semicolon", "java meme", "junior swe", "day in the life", "binary tree", "interview", "macbook", "thinkpad", "laptop"]):
                trap_reels.append(r)
        if len(trap_reels) < 4:
            trap_reels = input_reels[:4]
            
        progress_bar = st.progress(0, text="Evaluating Trap Scenario...")
        sim_history = []
        sim_results = []
        already_rec = []
        
        for idx, r in enumerate(trap_reels[:4], start=1):
            progress_bar.progress(idx / 4, text=f"Analyzing Trap Reel {idx}/4: {r.get('title')}...")
            sim_history.append(r)
            res = get_recommendation(sim_history, recommendation_pool, already_rec)
            if res.get("recommended_tech_reel") and res.get("recommended_tech_reel") not in ("None", "N/A"):
                already_rec.append(res["recommended_tech_reel"])
            sim_results.append(res)
            
        st.session_state.watch_history = sim_history
        st.session_state.results = sim_results
        st.session_state.selected_reel_id = None
        st.rerun()

with preset_col2:
    if st.button("🎲 Run Mixed/Unclear Scenario", help="Simulates watching 4 unrelated reels to verify honest low-confidence behavior", use_container_width=True):
        # Select mixed/unrelated reels (e.g. gaming, smart glasses, exams, CSS)
        mixed_reels = []
        for r in input_reels:
            text = (r.get("title", "") + " " + r.get("caption", "") + " " + r.get("category_hint", "")).lower()
            if any(k in text for k in ["gta", "gaming", "glasses", "gadget", "finals", "exams", "css", "webdev"]):
                mixed_reels.append(r)
        if len(mixed_reels) < 4:
            mixed_reels = input_reels[4:]
            
        progress_bar = st.progress(0, text="Evaluating Mixed Scenario...")
        sim_history = []
        sim_results = []
        already_rec = []
        
        for idx, r in enumerate(mixed_reels[:4], start=1):
            progress_bar.progress(idx / 4, text=f"Analyzing Mixed Reel {idx}/4: {r.get('title')}...")
            sim_history.append(r)
            res = get_recommendation(sim_history, recommendation_pool, already_rec)
            if res.get("recommended_tech_reel") and res.get("recommended_tech_reel") not in ("None", "N/A"):
                already_rec.append(res["recommended_tech_reel"])
            sim_results.append(res)
            
        st.session_state.watch_history = sim_history
        st.session_state.results = sim_results
        st.session_state.selected_reel_id = None
        st.rerun()

with preset_col3:
    # Progress indicator
    progress_val = len(st.session_state.watch_history) / total_reels
    st.progress(progress_val, text=f"Watched {len(st.session_state.watch_history)} of {total_reels} Reels ({int(progress_val*100)}%)")

with preset_col4:
    if st.button("🔄 Reset", use_container_width=True):
        st.session_state.watch_history = []
        st.session_state.results = []
        st.session_state.selected_reel_id = input_reels[0]["id"] if input_reels else None
        st.rerun()

st.markdown("<div style='margin-bottom: 1rem;'></div>", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Layout: Left Column (Reel Feed & Judge Controls) & Right Column (AI Output)
# -----------------------------------------------------------------------------
col_reel, col_rec = st.columns([1, 1.2], gap="large")

is_completed = len(unwatched_reels) == 0

with col_reel:
    st.subheader("📱 Student Scroll Feed")
    
    if not is_completed:
        # Determine which reel is currently selected to preview/watch
        valid_ids = [r["id"] for r in unwatched_reels]
        if st.session_state.selected_reel_id not in valid_ids:
            st.session_state.selected_reel_id = unwatched_reels[0]["id"]
            
        # Selectbox to let judge pick any unwatched reel
        reel_options = {r["id"]: f"{r['title']} [{r.get('category_hint', 'Reel')}]" for r in unwatched_reels}
        selected_id = st.selectbox(
            "👉 Choose next Reel to watch (Judge Control):",
            options=list(reel_options.keys()),
            format_func=lambda x: reel_options[x],
            index=list(reel_options.keys()).index(st.session_state.selected_reel_id) if st.session_state.selected_reel_id in reel_options else 0,
            key="reel_selector"
        )
        st.session_state.selected_reel_id = selected_id
        
        # Get active reel object
        current_reel = next((r for r in unwatched_reels if r["id"] == selected_id), unwatched_reels[0])
        current_step_num = len(st.session_state.watch_history) + 1
        
        reel_card_html = textwrap.dedent(f"""
        <div class="reel-phone-frame">
            <div class="reel-video-container">
                <div class="reel-header-overlay">
                    <span class="reel-step-tag">Step {current_step_num} of {total_reels}</span>
                    <span class="reel-hint-tag">{current_reel.get('category_hint', 'Reel')}</span>
                </div>
                <div class="reel-center-play">
                    <div class="reel-play-btn">▶</div>
                </div>
                <div class="reel-bottom-info">
                    <div class="reel-video-title">{current_reel.get('title', '')}</div>
                    <div class="reel-caption-overlay">{current_reel.get('caption', '')}</div>
                </div>
            </div>
        </div>
        """)
        st.markdown(reel_card_html, unsafe_allow_html=True)
        
        if st.button(f"▶ Watch Selected Reel ({current_reel.get('category_hint', 'Next')})", type="primary", use_container_width=True):
            with st.spinner("AI analyzing sequence pattern, diversity history & creator insights..."):
                try:
                    new_history = st.session_state.watch_history + [current_reel]
                    already_rec = [
                        r.get("recommended_tech_reel")
                        for r in st.session_state.results
                        if r.get("recommended_tech_reel") and r.get("recommended_tech_reel") not in ("None", "N/A")
                    ]
                    result = get_recommendation(new_history, recommendation_pool, already_rec)
                    st.session_state.watch_history = new_history
                    st.session_state.results.append(result)
                    
                    # Update selected_reel_id to next available unwatched reel
                    remaining = [r for r in input_reels if r["id"] not in [w["id"] for w in new_history]]
                    if remaining:
                        st.session_state.selected_reel_id = remaining[0]["id"]
                    st.rerun()
                except Exception as err:
                    st.error(f"Failed to generate recommendation: {err}")
    else:
        completed_html = textwrap.dedent(f"""
        <div class="reel-phone-frame" style="border-color: #059669;">
            <div class="reel-video-container" style="background: linear-gradient(180deg, #064e3b 0%, #022c22 100%);">
                <div class="reel-header-overlay">
                    <span class="reel-step-tag">Status</span>
                    <span class="reel-hint-tag" style="background-color: rgba(52, 211, 153, 0.2); color: #34d399; border-color: rgba(52, 211, 153, 0.4);">Complete</span>
                </div>
                <div class="reel-center-play">
                    <div class="reel-play-btn" style="background: rgba(52, 211, 153, 0.2); border-color: #34d399; color: #34d399; padding-left: 0;">✓</div>
                </div>
                <div class="reel-bottom-info">
                    <div class="reel-video-title">🎉 All {total_reels} Reels Watched!</div>
                    <div class="reel-caption-overlay" style="border-left-color: #34d399;">
                        The entire sequence has been evaluated. Review the final recommendation, reasoning trail, and creator suggestions below.
                    </div>
                </div>
            </div>
        </div>
        """)
        st.markdown(completed_html, unsafe_allow_html=True)
        
        if st.button("🔄 Reset Demo & Restart", type="primary", use_container_width=True):
            st.session_state.watch_history = []
            st.session_state.results = []
            st.session_state.selected_reel_id = input_reels[0]["id"] if input_reels else None
            st.rerun()

with col_rec:
    st.subheader("🧠 Live AI Recommendation & Reasoning")
    
    if st.session_state.results:
        latest_res = st.session_state.results[-1]
        
        if "error" in latest_res and latest_res.get("interest_detected") == "Error":
            st.error(f"⚠️ Recommendation Error: {latest_res.get('error', 'Unknown issue')}")
        else:
            confidence = str(latest_res.get("confidence", "Low"))
            conf_class = f"badge-confidence-{confidence.lower()}"
            category = str(latest_res.get("category", "Other"))
            cat_badge_class = get_category_badge_class(category)
            difficulty = str(latest_res.get("difficulty", "Beginner"))
            step_count = len(st.session_state.results)
            current_reel_title = str(latest_res.get("current_reel", "N/A"))
            interest_detected = str(latest_res.get("interest_detected", "N/A"))
            why_text = str(latest_res.get("why", "N/A"))
            rec_reel_title = str(latest_res.get("recommended_tech_reel", "N/A"))
            why_rec_text = str(latest_res.get("why_this_recommendation", "N/A"))
            
            # Creator tags
            creators = latest_res.get("suggested_creators", [])
            creators_html = ""
            if creators and isinstance(creators, list) and len(creators) > 0:
                valid_creators = [str(c).strip() for c in creators if str(c).strip()]
                if valid_creators:
                    pills = "".join([f'<span class="creator-pill">👤 {c}</span>' for c in valid_creators])
                    creators_html = (
                        '<div class="field-label" style="color: #1e40af; margin-top: 0.85rem;">SUGGESTED CREATORS & CHANNELS TO FOLLOW</div>'
                        f'<div style="margin-top: 0.25rem;">{pills}</div>'
                    )
            
            ai_card_html = textwrap.dedent(f"""
            <div class="ai-card">
                <div class="ai-card-header">
                    <div>
                        <span style="font-weight: 700; color: #0f172a; font-size: 1.1rem;">Step {step_count} Output</span>
                    </div>
                    <div class="ai-badge-group">
                        <span class="badge {conf_class}">Confidence: {confidence}</span>
                        <span class="badge {cat_badge_class}">{category}</span>
                        <span class="badge badge-difficulty">{difficulty}</span>
                    </div>
                </div>
                <div class="field-label">CURRENT REEL</div>
                <div class="field-value-primary" style="font-size: 1rem; color: #475569;">
                    {current_reel_title}
                </div>
                <div class="field-label">INTEREST DETECTED</div>
                <div class="field-value-primary" style="color: #1d4ed8;">
                    {interest_detected}
                </div>
                <div class="field-label">WHY (Pattern Across Sequence)</div>
                <div class="field-value-text">
                    {why_text}
                </div>
                <div class="rec-highlight">
                    <div class="field-label" style="color: #1e40af; margin-top: 0;">RECOMMENDED TECH REEL</div>
                    <div class="field-value-primary" style="color: #1e3a8a; margin-bottom: 0.35rem;">
                        🎬 {rec_reel_title}
                    </div>
                    <div class="field-label" style="color: #1e40af;">WHY THIS RECOMMENDATION</div>
                    <div class="field-value-text" style="color: #1e293b; margin-bottom: 0;">
                        {why_rec_text}
                    </div>
                    {creators_html}
                </div>
            </div>
            """)
            st.markdown(ai_card_html, unsafe_allow_html=True)
    else:
        empty_html = textwrap.dedent("""
        <div class="empty-card">
            <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">🎬 ➡️ 💡</div>
            <div style="font-weight: 600; font-size: 1.1rem; color: #1e293b; margin-bottom: 0.5rem;">
                No Reels Watched Yet
            </div>
            <p style="margin: 0; font-size: 0.9rem;">
                Select a Reel on the left or click <strong>"⚡ Run Trap Scenario"</strong> above to see the AI reasoning in action.
            </p>
        </div>
        """)
        st.markdown(empty_html, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Bottom Section: Reasoning Trail Timeline
# -----------------------------------------------------------------------------
st.markdown("---")
st.subheader("📈 Reasoning Trail (Evolution Across Steps)")
st.caption("Inspect how the AI transitions from low-confidence early signals to high-confidence holistic interest inference as evidence accumulates.")

if st.session_state.results:
    trail_rows = []
    for idx, res in enumerate(st.session_state.results, start=1):
        reel_name = res.get("current_reel", f"Reel {idx}")
        interest = res.get("interest_detected", "N/A")
        conf = str(res.get("confidence", "Low"))
        rec_title = res.get("recommended_tech_reel", "N/A")
        cat = str(res.get("category", "Other"))
        cat_badge_cls = get_category_badge_class(cat)
        
        conf_badge = f'<span class="badge badge-confidence-{conf.lower()}">{conf}</span>'
        cat_badge = f'<span class="badge {cat_badge_cls}" style="font-size: 0.7rem; padding: 0.15rem 0.5rem;">{cat}</span>'
        
        row_html = (
            f'<tr>'
            f'<td style="font-weight: 700; width: 70px;">Step {idx}</td>'
            f'<td style="width: 230px; font-weight: 500;">{reel_name}</td>'
            f'<td style="font-weight: 600; color: #1e40af;">{interest}</td>'
            f'<td style="width: 120px;">{conf_badge}</td>'
            f'<td>{rec_title} <span style="margin-left: 0.35rem;">{cat_badge}</span></td>'
            f'</tr>'
        )
        trail_rows.append(row_html)
        
    trail_html = (
        '<div class="trail-container">'
        '<table class="trail-table">'
        '<thead>'
        '<tr>'
        '<th>Step</th>'
        '<th>Watched Reel</th>'
        '<th>Interest Inferred</th>'
        '<th>Confidence</th>'
        '<th>Recommended Tech Reel</th>'
        '</tr>'
        '</thead>'
        '<tbody>'
        f'{"".join(trail_rows)}'
        '</tbody>'
        '</table>'
        '</div>'
    )
    st.markdown(trail_html, unsafe_allow_html=True)
else:
    st.info("The reasoning trail will populate here as you watch Reels.")
