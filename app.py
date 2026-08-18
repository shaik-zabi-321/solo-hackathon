import json
import textwrap
import streamlit as st
from ai_engine import get_recommendation

# -----------------------------------------------------------------------------
# Page Configuration & Accessibility-Enhanced Styling
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Reel Interest Recommender",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS: High contrast (WCAG AAA/AA), accessible font sizes (>=13.6px), visible focus rings
st.markdown(
    textwrap.dedent("""
    <style>
    /* Keyboard Focus Indicator */
    :focus-visible {
        outline: 2px solid #1d4ed8 !important;
        outline-offset: 2px !important;
    }
    button:focus-visible, select:focus-visible, input:focus-visible {
        outline: 2px solid #1d4ed8 !important;
        outline-offset: 2px !important;
    }

    /* Screen reader only utility */
    .sr-only {
        position: absolute;
        width: 1px;
        height: 1px;
        padding: 0;
        margin: -1px;
        overflow: hidden;
        clip: rect(0, 0, 0, 0);
        white-space: nowrap;
        border-width: 0;
    }

    /* Main container styling */
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 3rem;
        max-width: 1200px;
    }
    
    /* Header Section */
    .app-header {
        border-bottom: 2px solid #cbd5e1;
        padding-bottom: 0.85rem;
        margin-bottom: 1.25rem;
    }
    .app-title {
        font-size: 2.1rem;
        font-weight: 800;
        color: #0f172a;
        margin-bottom: 0.35rem;
        line-height: 1.2;
    }
    .app-subtitle {
        font-size: 1rem;
        color: #334155; /* High contrast: 9.5:1 */
        margin: 0;
        line-height: 1.5;
    }

    /* Preset bar */
    .preset-container {
        background-color: #f8fafc;
        border: 1px solid #cbd5e1;
        border-radius: 10px;
        padding: 0.85rem 1rem;
        margin-bottom: 1.25rem;
    }

    /* Phone-style Reel Card (Left Column) */
    .reel-phone-frame {
        max-width: 400px;
        margin: 0 auto 1.25rem auto;
        background: #0f172a;
        border: 2px solid #475569;
        border-radius: 20px;
        overflow: hidden;
        box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.25), 0 8px 10px -6px rgba(15, 23, 42, 0.2);
    }
    .reel-video-container {
        background: linear-gradient(180deg, #1e293b 0%, #0f172a 60%, #020617 100%);
        min-height: 360px;
        padding: 1.35rem;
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
        background-color: #ffffff;
        color: #0f172a; /* High contrast: 18.5:1 */
        font-size: 0.85rem;
        font-weight: 800;
        padding: 0.3rem 0.65rem;
        border-radius: 6px;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    .reel-hint-tag {
        background-color: rgba(14, 165, 233, 0.25);
        color: #e0f2fe; /* High contrast: 14.2:1 */
        border: 1px solid #38bdf8;
        font-size: 0.85rem;
        font-weight: 700;
        padding: 0.3rem 0.65rem;
        border-radius: 6px;
    }
    .reel-center-play {
        display: flex;
        justify-content: center;
        align-items: center;
        margin: 1.25rem 0;
    }
    .reel-play-btn {
        width: 56px;
        height: 56px;
        background: rgba(255, 255, 255, 0.2);
        border: 2px solid rgba(255, 255, 255, 0.8);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #ffffff;
        font-size: 1.35rem;
        padding-left: 3px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.4);
    }
    .reel-bottom-info {
        z-index: 2;
    }
    .reel-video-title {
        font-size: 1.18rem;
        font-weight: 800;
        color: #ffffff; /* High contrast: 19:1 */
        margin-bottom: 0.5rem;
        line-height: 1.35;
        text-shadow: 0 1px 3px rgba(0, 0, 0, 0.7);
    }
    .reel-caption-overlay {
        font-size: 0.9rem;
        color: #f1f5f9; /* High contrast: 15:1 */
        line-height: 1.45;
        background: rgba(15, 23, 42, 0.9);
        border-left: 3.5px solid #38bdf8;
        padding: 0.75rem 0.9rem;
        border-radius: 0 6px 6px 0;
    }

    /* AI Recommendation Card (Right Column) */
    .ai-card {
        background-color: #ffffff;
        border: 1.5px solid #cbd5e1;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.08);
        margin-bottom: 1.5rem;
    }
    .ai-card-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 0.85rem;
        padding-bottom: 0.75rem;
        border-bottom: 1.5px solid #e2e8f0;
    }
    .ai-badge-group {
        display: flex;
        gap: 0.45rem;
        flex-wrap: wrap;
    }
    .badge {
        font-size: 0.85rem; /* Accessible min font size */
        font-weight: 700;
        padding: 0.32rem 0.7rem;
        border-radius: 9999px;
        text-transform: uppercase;
        letter-spacing: 0.03em;
        display: inline-flex;
        align-items: center;
    }
    
    /* High Contrast Badges (WCAG AAA/AA compliant) */
    .badge-confidence-high { background-color: #f0fdf4; color: #14532d; border: 1.5px solid #86efac; } /* 8.2:1 */
    .badge-confidence-medium { background-color: #fffbeb; color: #78350f; border: 1.5px solid #fde68a; } /* 8.5:1 */
    .badge-confidence-low { background-color: #f1f5f9; color: #1e293b; border: 1.5px solid #cbd5e1; } /* 12.0:1 */
    
    /* Category Distinct Colors (High Contrast AAA) */
    .badge-cat-ai { background-color: #f5f3ff; color: #4c1d95; border: 1.5px solid #ddd6fe; } /* 10.5:1 */
    .badge-cat-dsa { background-color: #f0fdfa; color: #115e59; border: 1.5px solid #99f6e4; } /* 7.8:1 */
    .badge-cat-java { background-color: #fffbeb; color: #78350f; border: 1.5px solid #fde68a; } /* 8.5:1 */
    .badge-cat-hld { background-color: #eef2ff; color: #312e81; border: 1.5px solid #c7d2fe; } /* 11.2:1 */
    .badge-cat-cybersecurity { background-color: #fff1f2; color: #881337; border: 1.5px solid #fecdd3; } /* 9.5:1 */
    .badge-cat-cloud { background-color: #f0f9ff; color: #0369a1; border: 1.5px solid #bae6fd; } /* 7.1:1 */
    .badge-cat-hardware { background-color: #f8fafc; color: #0f172a; border: 1.5px solid #cbd5e1; } /* 17.0:1 */
    .badge-cat-career { background-color: #f0fdf4; color: #14532d; border: 1.5px solid #86efac; } /* 8.2:1 */
    .badge-cat-other { background-color: #fdf4ff; color: #701a75; border: 1.5px solid #f5d0fe; } /* 9.0:1 */

    .badge-difficulty { background-color: #faf5ff; color: #581c87; border: 1.5px solid #e9d5ff; } /* 10.2:1 */

    .field-label {
        font-size: 0.85rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #334155; /* High contrast: 9.5:1 */
        margin-top: 0.9rem;
        margin-bottom: 0.25rem;
    }
    .field-value-primary {
        font-size: 1.15rem;
        font-weight: 800;
        color: #0f172a;
        margin-bottom: 0.45rem;
    }
    .field-value-text {
        font-size: 0.95rem;
        color: #1e293b; /* High contrast: 14.6:1 */
        line-height: 1.55;
        margin-bottom: 0.75rem;
    }
    .rec-highlight {
        background-color: #eff6ff;
        border: 1.5px solid #93c5fd;
        border-radius: 8px;
        padding: 1.1rem;
        margin-top: 0.9rem;
    }

    .creator-pill {
        display: inline-block;
        background: #ffffff;
        border: 1.5px solid #93c5fd;
        color: #1e3a8a; /* High contrast: 10.8:1 */
        font-size: 0.88rem;
        font-weight: 700;
        padding: 0.3rem 0.7rem;
        border-radius: 6px;
        margin-right: 0.45rem;
        margin-top: 0.35rem;
    }

    /* Reasoning Trail Timeline */
    .trail-container {
        background-color: #ffffff;
        border: 1.5px solid #cbd5e1;
        border-radius: 12px;
        padding: 1.5rem;
        margin-top: 1rem;
        overflow-x: auto;
    }
    .trail-table {
        width: 100%;
        border-collapse: collapse;
        margin-top: 0.75rem;
    }
    .trail-table th {
        text-align: left;
        padding: 0.75rem;
        font-size: 0.85rem;
        font-weight: 800;
        color: #1e293b; /* High contrast: 14.6:1 */
        text-transform: uppercase;
        border-bottom: 2px solid #94a3b8;
    }
    .trail-table td {
        padding: 0.85rem 0.75rem;
        font-size: 0.92rem;
        color: #0f172a;
        border-bottom: 1px solid #e2e8f0;
    }
    .trail-table tr:last-child td {
        border-bottom: none;
    }
    
    /* Empty state card */
    .empty-card {
        background-color: #f8fafc;
        border: 2px dashed #94a3b8;
        border-radius: 12px;
        padding: 2.5rem 1.5rem;
        text-align: center;
        color: #334155;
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
    <header class="app-header" role="banner">
        <h1 class="app-title"><span aria-hidden="true">🎯</span> Reel Interest Recommender</h1>
        <p class="app-subtitle">
            Inferring student technical interests from scrolling behavior across time — with anti-trap guardrails, diversity guards, and creator recommendations.
        </p>
    </header>
    """),
    unsafe_allow_html=True
)

# Preset Demo Controls Bar
preset_col1, preset_col2, preset_col3, preset_col4 = st.columns([1.2, 1.2, 1.6, 0.8])

with preset_col1:
    if st.button(
        "⚡ Run Trap Scenario", 
        help="Simulate the 4-reel SWE career trap sequence (Java meme -> SWE life -> Interview joke -> Laptop comparison) to verify broad interest detection", 
        use_container_width=True
    ):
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
            progress_bar.progress(idx / 4, text=f"Analyzing Trap Reel {idx} of 4: {r.get('title')}...")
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
    if st.button(
        "🎲 Run Mixed Scenario", 
        help="Simulate watching 4 unrelated reels (gaming, gadgets, exams, webdev) to verify calibrated low-confidence behavior", 
        use_container_width=True
    ):
        # Select mixed/unrelated reels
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
            progress_bar.progress(idx / 4, text=f"Analyzing Mixed Reel {idx} of 4: {r.get('title')}...")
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
    # Accessible Progress indicator
    progress_val = len(st.session_state.watch_history) / total_reels
    st.progress(
        progress_val, 
        text=f"Watched {len(st.session_state.watch_history)} of {total_reels} Reels ({int(progress_val*100)}%)"
    )

with preset_col4:
    if st.button(
        "🔄 Reset Demo", 
        help="Reset watch history and session state back to the beginning", 
        use_container_width=True
    ):
        st.session_state.watch_history = []
        st.session_state.results = []
        st.session_state.selected_reel_id = input_reels[0]["id"] if input_reels else None
        st.rerun()

st.markdown("<div style='margin-bottom: 0.75rem;'></div>", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Layout: Left Column (Reel Feed & Judge Controls) & Right Column (AI Output)
# -----------------------------------------------------------------------------
col_reel, col_rec = st.columns([1, 1.2], gap="large")

is_completed = len(unwatched_reels) == 0

with col_reel:
    st.subheader("📱 Student Scroll Feed")
    
    if not is_completed:
        valid_ids = [r["id"] for r in unwatched_reels]
        if st.session_state.selected_reel_id not in valid_ids:
            st.session_state.selected_reel_id = unwatched_reels[0]["id"]
            
        # Accessible selectbox with clear label and help tooltip
        reel_options = {r["id"]: f"{r['title']} [{r.get('category_hint', 'Reel')}]" for r in unwatched_reels}
        selected_id = st.selectbox(
            "Choose a Reel to watch next (Judge Selection):",
            options=list(reel_options.keys()),
            format_func=lambda x: reel_options[x],
            index=list(reel_options.keys()).index(st.session_state.selected_reel_id) if st.session_state.selected_reel_id in reel_options else 0,
            key="reel_selector",
            help="Select any unwatched Reel from the list to analyze next"
        )
        st.session_state.selected_reel_id = selected_id
        
        current_reel = next((r for r in unwatched_reels if r["id"] == selected_id), unwatched_reels[0])
        current_step_num = len(st.session_state.watch_history) + 1
        
        reel_card_html = textwrap.dedent(f"""
        <div class="reel-phone-frame" role="region" aria-label="Current Reel Preview">
            <div class="reel-video-container">
                <div class="reel-header-overlay">
                    <span class="reel-step-tag">Step {current_step_num} of {total_reels}</span>
                    <span class="reel-hint-tag">Topic: {current_reel.get('category_hint', 'Reel')}</span>
                </div>
                <div class="reel-center-play">
                    <div class="reel-play-btn" aria-hidden="true">▶</div>
                </div>
                <div class="reel-bottom-info">
                    <div class="reel-video-title">{current_reel.get('title', '')}</div>
                    <div class="reel-caption-overlay">{current_reel.get('caption', '')}</div>
                </div>
            </div>
        </div>
        """)
        st.markdown(reel_card_html, unsafe_allow_html=True)
        
        button_label = f"▶ Watch Selected Reel: {current_reel.get('title', 'Next')[:32]}..."
        if st.button(button_label, type="primary", help="Watch this Reel and trigger AI interest inference", use_container_width=True):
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
                    
                    remaining = [r for r in input_reels if r["id"] not in [w["id"] for w in new_history]]
                    if remaining:
                        st.session_state.selected_reel_id = remaining[0]["id"]
                    st.rerun()
                except Exception as err:
                    st.error(f"Failed to generate recommendation: {err}")
    else:
        completed_html = textwrap.dedent(f"""
        <div class="reel-phone-frame" style="border-color: #166534;" role="region" aria-label="Demo Status Complete">
            <div class="reel-video-container" style="background: linear-gradient(180deg, #064e3b 0%, #022c22 100%);">
                <div class="reel-header-overlay">
                    <span class="reel-step-tag">Status</span>
                    <span class="reel-hint-tag" style="background-color: rgba(52, 211, 153, 0.25); color: #dcfce7; border-color: #4ade80;">Complete</span>
                </div>
                <div class="reel-center-play">
                    <div class="reel-play-btn" style="background: rgba(52, 211, 153, 0.25); border-color: #86efac; color: #dcfce7; padding-left: 0;" aria-hidden="true">✓</div>
                </div>
                <div class="reel-bottom-info">
                    <div class="reel-video-title">🎉 All {total_reels} Reels Watched!</div>
                    <div class="reel-caption-overlay" style="border-left-color: #4ade80;">
                        The entire sequence has been evaluated. Review the final recommendation, reasoning trail, and creator suggestions below.
                    </div>
                </div>
            </div>
        </div>
        """)
        st.markdown(completed_html, unsafe_allow_html=True)
        
        if st.button("🔄 Reset Demo & Restart", type="primary", help="Reset all watch history and start over", use_container_width=True):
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
                    pills = "".join([f'<span class="creator-pill" role="listitem"><span aria-hidden="true">👤</span> {c}</span>' for c in valid_creators])
                    creators_html = (
                        '<div class="field-label" style="color: #1e3a8a; margin-top: 0.9rem;">SUGGESTED CREATORS & CHANNELS TO FOLLOW</div>'
                        f'<div role="list" aria-label="Suggested Tech Creators" style="margin-top: 0.25rem;">{pills}</div>'
                    )
            
            ai_card_html = textwrap.dedent(f"""
            <div class="ai-card" role="region" aria-label="AI Recommendation Output Step {step_count}">
                <div class="ai-card-header">
                    <div>
                        <span style="font-weight: 800; color: #0f172a; font-size: 1.15rem;">Step {step_count} Evaluation</span>
                    </div>
                    <div class="ai-badge-group">
                        <span class="badge {conf_class}">Confidence: {confidence}</span>
                        <span class="badge {cat_badge_class}">Category: {category}</span>
                        <span class="badge badge-difficulty">Level: {difficulty}</span>
                    </div>
                </div>
                <div class="field-label">CURRENT REEL</div>
                <div class="field-value-primary" style="font-size: 1.05rem; color: #334155;">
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
                    <div class="field-label" style="color: #1e3a8a; margin-top: 0;">RECOMMENDED TECH REEL</div>
                    <div class="field-value-primary" style="color: #172554; margin-bottom: 0.4rem;">
                        <span aria-hidden="true">🎬</span> {rec_reel_title}
                    </div>
                    <div class="field-label" style="color: #1e3a8a;">WHY THIS RECOMMENDATION</div>
                    <div class="field-value-text" style="color: #0f172a; margin-bottom: 0;">
                        {why_rec_text}
                    </div>
                    {creators_html}
                </div>
            </div>
            """)
            st.markdown(ai_card_html, unsafe_allow_html=True)
    else:
        empty_html = textwrap.dedent("""
        <div class="empty-card" role="region" aria-label="Empty State">
            <div style="font-size: 2.5rem; margin-bottom: 0.5rem;" aria-hidden="true">🎬 ➡️ 💡</div>
            <div style="font-weight: 800; font-size: 1.15rem; color: #0f172a; margin-bottom: 0.5rem;">
                No Reels Watched Yet
            </div>
            <p style="margin: 0; font-size: 0.95rem; color: #334155;">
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
        cat_badge = f'<span class="badge {cat_badge_cls}" style="font-size: 0.78rem; padding: 0.2rem 0.55rem;">{cat}</span>'
        
        row_html = (
            f'<tr>'
            f'<td style="font-weight: 800; width: 75px;">Step {idx}</td>'
            f'<td style="width: 230px; font-weight: 600;">{reel_name}</td>'
            f'<td style="font-weight: 700; color: #1e40af;">{interest}</td>'
            f'<td style="width: 120px;">{conf_badge}</td>'
            f'<td>{rec_title} <span style="margin-left: 0.35rem;">{cat_badge}</span></td>'
            f'</tr>'
        )
        trail_rows.append(row_html)
        
    trail_html = (
        '<div class="trail-container">'
        '<table class="trail-table" role="table" aria-label="Step-by-step reasoning trail timeline">'
        '<caption class="sr-only">Step-by-step history of inferred interests, confidence ratings, and tech recommendations</caption>'
        '<thead>'
        '<tr>'
        '<th scope="col">Step</th>'
        '<th scope="col">Watched Reel</th>'
        '<th scope="col">Interest Inferred</th>'
        '<th scope="col">Confidence</th>'
        '<th scope="col">Recommended Tech Reel</th>'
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
