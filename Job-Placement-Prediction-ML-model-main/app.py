from pathlib import Path

import html

import joblib
import streamlit as st

from utils.validation import CATEGORY_OPTIONS, profile_to_frame, validate_profile


MODEL_PATH = Path(__file__).parent / "models" / "placement_pipeline.joblib"


st.set_page_config(
    page_title="Nexa | CS/IT Career Intelligence",
    page_icon="N",
    layout="wide",
    initial_sidebar_state="collapsed",
)


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


def inject_styles():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Space+Grotesk:wght@400;500;600;700&display=swap');

        :root {
            --ink: #f4f7fb;
            --muted: #96a2b5;
            --subtle: #68768a;
            --line: rgba(160, 178, 202, 0.16);
            --line-strong: rgba(160, 178, 202, 0.30);
            --canvas: #080b11;
            --surface: #0e131c;
            --surface-raised: #121a25;
            --cyan: #65e5d0;
            --blue: #81a8ff;
            --violet: #a78bfa;
            --good: #65e5d0;
            --warn: #f5c76b;
            --radius: 16px;
        }

        html { scroll-behavior: smooth; }
        .stApp {
            color: var(--ink);
            background:
                radial-gradient(circle at 80% 0%, rgba(75, 104, 180, 0.16), transparent 28rem),
                radial-gradient(circle at 10% 14%, rgba(52, 177, 164, 0.08), transparent 26rem),
                linear-gradient(180deg, #080b11 0%, #0a0e15 52%, #080b11 100%);
            font-family: "Space Grotesk", "Avenir Next", "Segoe UI", sans-serif;
        }
        .stApp::before {
            content: "";
            position: fixed;
            inset: 0;
            pointer-events: none;
            opacity: 0.22;
            background-image: linear-gradient(rgba(255,255,255,0.025) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,0.025) 1px, transparent 1px);
            background-size: 56px 56px;
            mask-image: linear-gradient(to bottom, black, transparent 72%);
        }
        .block-container { max-width: 1240px; padding: 1.25rem 2rem 4rem; }
        header[data-testid="stHeader"] { background: transparent; }
        [data-testid="stToolbar"] { visibility: hidden; }
        [data-testid="stSidebar"] { display: none; }
        h1, h2, h3, p { font-family: inherit; }
        h1, h2, h3 { letter-spacing: -0.035em; }
        .stMarkdown, .stCaption { color: var(--muted); }
        a { color: inherit; }

        .topbar {
            position: sticky;
            top: 0.7rem;
            z-index: 10;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 1rem;
            padding: 0.7rem 0.85rem 0.7rem 1rem;
            margin-bottom: 4.8rem;
            border: 1px solid var(--line);
            border-radius: 14px;
            background: rgba(8, 11, 17, 0.78);
            backdrop-filter: blur(18px);
            box-shadow: 0 14px 40px rgba(0,0,0,0.18);
        }
        .brand { display: flex; align-items: center; gap: 0.65rem; font-weight: 600; letter-spacing: -0.02em; }
        .brand-mark { display: grid; place-items: center; width: 30px; height: 30px; border-radius: 9px; color: #081014; background: var(--cyan); font-family: "DM Mono", monospace; font-size: 0.78rem; font-weight: 500; }
        .brand-meta { color: var(--subtle); font-family: "DM Mono", monospace; font-size: 0.65rem; letter-spacing: 0.08em; text-transform: uppercase; }
        .nav-links { display: flex; align-items: center; gap: 1.45rem; color: var(--muted); font-size: 0.82rem; }
        .nav-links a { text-decoration: none; transition: color 180ms ease; }
        .nav-links a:hover { color: var(--ink); }
        .nav-cta { padding: 0.55rem 0.85rem; border: 1px solid rgba(101,229,208,0.42); border-radius: 9px; color: var(--cyan) !important; }

        .eyebrow { display: flex; align-items: center; gap: 0.6rem; color: var(--cyan); font-family: "DM Mono", monospace; font-size: 0.70rem; letter-spacing: 0.12em; text-transform: uppercase; }
        .eyebrow::before { content: ""; width: 22px; height: 1px; background: var(--cyan); }
        .hero-grid { display: grid; grid-template-columns: minmax(0, 1.12fr) minmax(320px, 0.88fr); gap: 4rem; align-items: center; min-height: 510px; }
        .hero-copy h1 { max-width: 720px; margin: 1.1rem 0 1.25rem; color: var(--ink); font-size: clamp(3.1rem, 7vw, 6.4rem); line-height: 0.94; font-weight: 600; }
        .hero-copy h1 span { color: transparent; background: linear-gradient(110deg, var(--cyan), var(--blue)); background-clip: text; -webkit-background-clip: text; }
        .hero-copy p { max-width: 570px; margin-bottom: 1.8rem; color: var(--muted); font-size: 1.05rem; line-height: 1.7; }
        .hero-actions { display: flex; flex-wrap: wrap; align-items: center; gap: 0.75rem; }
        .hero-button { display: inline-flex; align-items: center; gap: 0.55rem; padding: 0.78rem 1rem; border-radius: 10px; color: #061014; background: var(--cyan); font-size: 0.88rem; font-weight: 600; text-decoration: none; transition: transform 180ms ease, box-shadow 180ms ease; }
        .hero-button:hover { color: #061014; transform: translateY(-2px); box-shadow: 0 10px 30px rgba(101,229,208,0.18); }
        .hero-link { color: var(--muted); font-size: 0.86rem; text-decoration: none; }
        .hero-link:hover { color: var(--ink); }
        .hero-meta { display: flex; flex-wrap: wrap; gap: 1.2rem; margin-top: 2.1rem; color: var(--subtle); font-family: "DM Mono", monospace; font-size: 0.68rem; }
        .hero-meta strong { color: var(--ink); font-weight: 500; }

        .score-orbit { position: relative; min-height: 340px; display: grid; place-items: center; }
        .score-orbit::before { content: ""; position: absolute; width: 270px; height: 270px; border: 1px solid rgba(101,229,208,0.15); border-radius: 50%; box-shadow: 0 0 80px rgba(101,229,208,0.07); }
        .score-card { position: relative; width: min(100%, 350px); padding: 1.25rem; border: 1px solid var(--line-strong); border-radius: var(--radius); background: linear-gradient(145deg, rgba(20,29,42,0.95), rgba(11,16,24,0.94)); box-shadow: 0 30px 80px rgba(0,0,0,0.34); animation: float 5s ease-in-out infinite; }
        .score-card-top { display: flex; justify-content: space-between; color: var(--muted); font-family: "DM Mono", monospace; font-size: 0.68rem; text-transform: uppercase; letter-spacing: 0.06em; }
        .score-value { display: flex; align-items: baseline; gap: 0.35rem; margin: 1.55rem 0 1.35rem; }
        .score-value strong { color: var(--ink); font-size: 4.8rem; line-height: 0.9; letter-spacing: -0.08em; }
        .score-value span { color: var(--subtle); font-family: "DM Mono", monospace; }
        .score-status { color: var(--cyan); font-size: 0.88rem; font-weight: 600; }
        .score-bars { display: grid; gap: 0.72rem; margin-top: 1.35rem; }
        .score-bar { display: grid; grid-template-columns: 100px 1fr 30px; align-items: center; gap: 0.6rem; color: var(--muted); font-size: 0.72rem; }
        .score-bar i { display: block; height: 4px; overflow: hidden; border-radius: 99px; background: rgba(255,255,255,0.09); }
        .score-bar i::after { content: ""; display: block; width: var(--fill); height: 100%; border-radius: inherit; background: linear-gradient(90deg, var(--cyan), var(--blue)); }
        .score-bar b { color: var(--ink); font-family: "DM Mono", monospace; font-size: 0.65rem; font-weight: 400; text-align: right; }

        .section-intro { max-width: 690px; margin: 6.5rem 0 2rem; }
        .section-intro h2 { margin: 0.7rem 0 0.7rem; color: var(--ink); font-size: clamp(1.9rem, 4vw, 3rem); line-height: 1.05; }
        .section-intro p { margin: 0; color: var(--muted); line-height: 1.65; }
        .step-line { display: flex; align-items: center; gap: 0.55rem; margin: 0 0 1.5rem; color: var(--subtle); font-family: "DM Mono", monospace; font-size: 0.67rem; letter-spacing: 0.08em; text-transform: uppercase; }
        .step-line span { color: var(--cyan); }
        .step-line::after { content: ""; width: 44px; height: 1px; background: var(--line-strong); }

        [data-testid="stVerticalBlockBorderWrapper"] { border-color: var(--line) !important; border-radius: var(--radius) !important; background: rgba(14, 19, 28, 0.72) !important; }
        .section-heading { margin: 0.3rem 0 1rem; }
        .section-heading .section-kicker { color: var(--cyan); font-family: "DM Mono", monospace; font-size: 0.66rem; letter-spacing: 0.1em; text-transform: uppercase; }
        .section-heading h3 { margin: 0.4rem 0 0.35rem; color: var(--ink); font-size: 1.28rem; }
        .section-heading p { margin: 0; color: var(--subtle); font-size: 0.82rem; }
        div[data-testid="stNumberInput"] label, div[data-testid="stSelectbox"] label, div[data-testid="stSlider"] label { color: #c2ccda !important; font-size: 0.80rem !important; font-weight: 500 !important; }
        div[data-baseweb="input"], div[data-baseweb="select"] > div { min-height: 44px; border-color: var(--line-strong) !important; border-radius: 10px !important; background: rgba(8, 11, 17, 0.65) !important; }
        div[data-baseweb="input"]:focus-within, div[data-baseweb="select"] > div:focus-within { border-color: var(--cyan) !important; box-shadow: 0 0 0 3px rgba(101,229,208,0.10) !important; }
        div[data-baseweb="input"] input, div[data-baseweb="select"] * { color: var(--ink) !important; }
        div[data-testid="stSlider"] [role="slider"] { background: var(--cyan) !important; border-color: var(--cyan) !important; }
        div[data-testid="stSlider"] [data-testid="stTickBar"] { background: var(--line-strong) !important; }
        .stButton > button { min-height: 46px; border: 1px solid rgba(101,229,208,0.55); border-radius: 10px; color: #061014; background: var(--cyan); font-weight: 600; transition: transform 180ms ease, box-shadow 180ms ease, background 180ms ease; }
        .stButton > button:hover { border-color: var(--cyan); color: #061014; background: #83edde; transform: translateY(-2px); box-shadow: 0 12px 30px rgba(101,229,208,0.16); }
        .stButton > button:focus-visible { box-shadow: 0 0 0 4px rgba(101,229,208,0.20) !important; }
        [data-testid="stAlert"] { border: 1px solid var(--line); border-radius: 12px; background: rgba(18, 26, 37, 0.82); }
        [data-testid="stMetric"] { padding: 1rem; border: 1px solid var(--line); border-radius: 12px; background: rgba(18, 26, 37, 0.72); }
        [data-testid="stMetricLabel"] { color: var(--muted) !important; }
        [data-testid="stMetricValue"] { color: var(--cyan) !important; }
        hr { border-color: var(--line); }

        .result-shell { display: grid; grid-template-columns: minmax(260px, 0.8fr) minmax(0, 1.2fr); gap: 2rem; align-items: center; padding: 1.4rem; border: 1px solid var(--line-strong); border-radius: var(--radius); background: linear-gradient(135deg, rgba(18, 26, 37, 0.94), rgba(10, 15, 23, 0.92)); }
        .result-kicker { color: var(--cyan); font-family: "DM Mono", monospace; font-size: 0.67rem; letter-spacing: 0.1em; text-transform: uppercase; }
        .result-shell h2 { margin: 0.6rem 0 0.4rem; color: var(--ink); font-size: 1.8rem; }
        .result-shell p { color: var(--muted); line-height: 1.6; }
        .gauge { width: 190px; height: 190px; display: grid; place-items: center; margin: 0 auto; border-radius: 50%; background: conic-gradient(var(--cyan) calc(var(--probability) * 1%), rgba(255,255,255,0.08) 0); box-shadow: 0 0 55px rgba(101,229,208,0.10); }
        .gauge::before { content: ""; position: absolute; width: 148px; height: 148px; border-radius: 50%; background: #0d141e; }
        .gauge-content { position: relative; z-index: 1; text-align: center; }
        .gauge-content strong { display: block; color: var(--ink); font-size: 2.7rem; letter-spacing: -0.07em; }
        .gauge-content span { color: var(--subtle); font-family: "DM Mono", monospace; font-size: 0.62rem; text-transform: uppercase; }
        .insight-title { margin: 2rem 0 0.7rem; color: var(--ink); font-size: 1.25rem; }
        .insight-note { color: var(--subtle); font-size: 0.78rem; }
        .insight-list { display: grid; gap: 0.6rem; }
        .insight-item { padding: 0.72rem 0.85rem; border: 1px solid var(--line); border-radius: 10px; color: var(--muted); background: rgba(14, 19, 28, 0.54); font-size: 0.84rem; }
        .insight-item strong { margin-right: 0.4rem; color: var(--cyan); font-family: "DM Mono", monospace; font-size: 0.68rem; }
        .footer-line { display: flex; justify-content: space-between; gap: 1rem; margin-top: 5rem; padding-top: 1rem; border-top: 1px solid var(--line); color: var(--subtle); font-family: "DM Mono", monospace; font-size: 0.66rem; }

        @keyframes float { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-7px); } }
        @media (max-width: 820px) {
            .block-container { padding: 0.9rem 1rem 3rem; }
            .topbar { margin-bottom: 3rem; }
            .nav-links a:not(.nav-cta) { display: none; }
            .hero-grid { grid-template-columns: 1fr; gap: 2rem; min-height: auto; }
            .hero-copy h1 { font-size: clamp(3rem, 16vw, 5rem); }
            .score-orbit { min-height: 300px; }
            .section-intro { margin-top: 4rem; }
            .result-shell { grid-template-columns: 1fr; }
        }
        @media (max-width: 520px) {
            .brand-meta { display: none; }
            .hero-meta { gap: 0.7rem; flex-direction: column; }
            .score-card { width: 100%; }
            .score-orbit::before { width: 230px; height: 230px; }
            .footer-line { flex-direction: column; }
        }
        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after { scroll-behavior: auto !important; animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def section_heading(kicker, title, description):
    st.markdown(
        f"""
        <div class="section-heading">
            <div class="section-kicker">{html.escape(kicker)}</div>
            <h3>{html.escape(title)}</h3>
            <p>{html.escape(description)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def collect_profile():
    st.markdown('<div id="predictor"></div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="step-line"><span>01</span> Profile signal map</div>',
        unsafe_allow_html=True,
    )

    with st.container(border=True):
        section_heading("Academic profile", "Your foundation", "The baseline context behind your technical trajectory.")
        academic_col1, academic_col2, academic_col3 = st.columns(3)
        with academic_col1:
            cgpa = st.number_input("CGPA", min_value=0.0, max_value=10.0, value=7.5, step=0.1)
        with academic_col2:
            backlogs = st.number_input("Current Backlogs", min_value=0, max_value=20, value=0, step=1)
        with academic_col3:
            degree = st.selectbox("Degree", CATEGORY_OPTIONS["degree"])

    with st.container(border=True):
        section_heading("Coding profile", "Practice becomes signal", "Coding consistency and problem-solving depth in one view.")
        coding_col1, coding_col2, coding_col3 = st.columns(3)
        with coding_col1:
            programming_languages = st.number_input("Programming Languages Known", 0, 15, 3)
            dsa_level = st.selectbox("DSA Skill Level", CATEGORY_OPTIONS["dsa_level"])
        with coding_col2:
            leetcode_solved = st.number_input("LeetCode Problems Solved", 0, 2000, 80)
            leetcode_streak = st.number_input("LeetCode Maximum Streak", 0, 500, 15)
        with coding_col3:
            competitive_rating = st.number_input("Competitive Programming Rating", 0, 4000, 0)

    with st.container(border=True):
        section_heading("Technical profile", "Choose your edge", "The domain and breadth of tools you bring to a first role.")
        technical_col1, technical_col2 = st.columns(2)
        with technical_col1:
            primary_domain = st.selectbox("Primary Technical Domain", CATEGORY_OPTIONS["primary_domain"])
        with technical_col2:
            technical_skills_count = st.number_input("Technical Skills Count", 0, 40, 6)

    with st.container(border=True):
        section_heading("Projects and GitHub", "Proof over promise", "Show how much of your learning has become visible, shipped work.")
        project_col1, project_col2, project_col3 = st.columns(3)
        with project_col1:
            projects_count = st.number_input("Projects Completed", 0, 50, 3)
            major_projects = st.number_input("Major / Production-Level Projects", 0, 50, 1)
        with project_col2:
            deployed_projects = st.number_input("Deployed Projects", 0, 50, 1)
            github_repos = st.number_input("GitHub Repositories", 0, 200, 8)
        with project_col3:
            github_activity = st.selectbox("GitHub Activity Level", CATEGORY_OPTIONS["github_activity"])
            open_source = st.number_input("Open Source Contributions", 0, 500, 2)

    with st.container(border=True):
        section_heading("Internship experience", "Context that compounds", "Experience is one signal among many, never a guarantee.")
        internship_col1, internship_col2, internship_col3 = st.columns(3)
        with internship_col1:
            internship_type = st.selectbox("Internship Type", CATEGORY_OPTIONS["internship_type"])
        with internship_col2:
            internships_count = st.number_input("Number of Internships", 0, 10, 0)
        with internship_col3:
            internship_months = st.number_input("Internship Duration (Months)", 0, 60, 0)

    with st.container(border=True):
        section_heading("Achievements", "Signals of initiative", "Certifications and competitions add context to the profile.")
        achievement_col1, achievement_col2, achievement_col3 = st.columns(3)
        with achievement_col1:
            certifications_count = st.number_input("Relevant Certifications", 0, 30, 2)
        with achievement_col2:
            hackathons_participated = st.number_input("Hackathons Participated", 0, 50, 1)
        with achievement_col3:
            hackathons_won = st.number_input("Hackathons Won / Finalist", 0, 50, 0)

    with st.container(border=True):
        section_heading("Career readiness", "Make it legible", "The human skills that help technical work land in a real interview.")
        readiness_col1, readiness_col2 = st.columns(2)
        with readiness_col1:
            resume_score = st.slider("Resume Quality Score", 0, 100, 68)
            communication_score = st.slider("Communication Skill", 1, 10, 6)
        with readiness_col2:
            aptitude_score = st.slider("Aptitude Skill", 1, 10, 6)
            technical_interview_score = st.slider("Technical Interview Preparation", 1, 10, 6)

    return {
        "cgpa": cgpa,
        "backlogs": backlogs,
        "degree": degree,
        "programming_languages": programming_languages,
        "dsa_level": dsa_level,
        "leetcode_solved": leetcode_solved,
        "leetcode_streak": leetcode_streak,
        "competitive_programming_rating": competitive_rating,
        "primary_domain": primary_domain,
        "technical_skills_count": technical_skills_count,
        "projects_count": projects_count,
        "major_projects": major_projects,
        "deployed_projects": deployed_projects,
        "github_repos": github_repos,
        "internship_type": internship_type,
        "internships_count": internships_count,
        "internship_months": internship_months,
        "certifications_count": certifications_count,
        "hackathons_participated": hackathons_participated,
        "hackathons_won": hackathons_won,
        "resume_score": resume_score,
        "communication_score": communication_score,
        "aptitude_score": aptitude_score,
        "technical_interview_score": technical_interview_score,
        "open_source_contributions": open_source,
        "github_activity": github_activity,
    }


def show_profile_insights(profile):
    strong_indicators = []
    improvement_areas = []
    if profile["cgpa"] >= 8:
        strong_indicators.append("Good CGPA")
    else:
        improvement_areas.append("Strengthen academic consistency")
    if profile["dsa_level"] == "Advanced" or profile["leetcode_solved"] >= 150:
        strong_indicators.append("Strong coding practice")
    else:
        improvement_areas.append("More DSA practice")
    if profile["internship_type"] != "None":
        strong_indicators.append("Internship experience")
    else:
        improvement_areas.append("Seek internship experience")
    if profile["deployed_projects"] >= 2:
        strong_indicators.append("Deployed project experience")
    else:
        improvement_areas.append("Build and deploy more projects")
    if profile["technical_interview_score"] < 6:
        improvement_areas.append("Technical interview preparation")

    st.markdown('<div id="insights"></div>', unsafe_allow_html=True)
    st.markdown('<div class="insight-title">Profile notes</div>', unsafe_allow_html=True)
    st.caption("Rule-based observations from this profile, not causal or model-generated claims.")
    insight_col1, insight_col2 = st.columns(2)
    with insight_col1:
        st.markdown("**Strong indicators**")
        st.markdown(
            '<div class="insight-list">'
            + "".join(
                f'<div class="insight-item"><strong>PLUS</strong>{html.escape(item)}</div>'
                for item in (strong_indicators or ["Continue building a balanced profile"])
            )
            + "</div>",
            unsafe_allow_html=True,
        )
    with insight_col2:
        st.markdown("**Areas to strengthen**")
        st.markdown(
            '<div class="insight-list">'
            + "".join(
                f'<div class="insight-item"><strong>NEXT</strong>{html.escape(item)}</div>'
                for item in (improvement_areas or ["Keep practicing and documenting your work"])
            )
            + "</div>",
            unsafe_allow_html=True,
        )


def show_result(prediction, placement_probability):
    result_title = "Strong placement potential" if prediction else "More preparation may help"
    result_copy = (
        "The submitted profile presents several signals aligned with the synthetic training data."
        if prediction
        else "The submitted profile has room to build stronger signals across the measured areas."
    )
    probability = round(placement_probability * 100, 1)
    st.markdown('<div id="result"></div>', unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="result-shell">
            <div class="gauge" style="--probability: {probability};">
                <div class="gauge-content"><strong>{probability:.0f}%</strong><span>model estimate</span></div>
            </div>
            <div>
                <div class="result-kicker">AI career analysis</div>
                <h2>{html.escape(result_title)}</h2>
                <p>{html.escape(result_copy)}</p>
                <p class="insight-note">This is an educational estimate, not a hiring decision. Real outcomes depend on interviews, role requirements, hiring conditions, and individual performance.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_how_it_works():
    st.markdown('<div id="how-it-works"></div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="section-intro">
            <div class="eyebrow">How it works</div>
            <h2>A clearer signal from a fuller profile.</h2>
            <p>Turn scattered career evidence into one concise, explainable model estimate. The system keeps the decision with you.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    columns = st.columns(3)
    steps = [
        ("01", "Map your profile", "Share academic, coding, project, internship, and readiness signals."),
        ("02", "Run the analysis", "A persisted scikit-learn pipeline applies the same preprocessing used in training."),
        ("03", "Read the estimate", "Use the output as a conversation starter for your next career move."),
    ]
    for column, (number, title, description) in zip(columns, steps):
        with column:
            st.markdown(
                f"<div class=\"insight-item\"><strong>{number}</strong><br><b>{html.escape(title)}</b><br><span>{html.escape(description)}</span></div>",
                unsafe_allow_html=True,
            )


def main():
    inject_styles()
    st.markdown(
        """
        <div id="overview" class="topbar">
            <div class="brand"><div class="brand-mark">N</div><div>Nexa <span class="brand-meta">/ career intelligence</span></div></div>
            <div class="nav-links"><a href="#overview">Overview</a><a href="#predictor">Predict</a><a href="#how-it-works">How it works</a><a class="nav-cta" href="#predictor">Start analysis</a></div>
        </div>
        <section class="hero-grid">
            <div class="hero-copy">
                <div class="eyebrow">AI-powered career intelligence</div>
                <h1>Build a sharper path to your <span>next tech role.</span></h1>
                <p>Analyze the signals behind your technical profile, from coding practice and shipped projects to internships and interview readiness.</p>
                <div class="hero-actions"><a class="hero-button" href="#predictor">Analyze my profile <span>-></span></a><a class="hero-link" href="#how-it-works">See how it works</a></div>
                <div class="hero-meta"><span><strong>26</strong> profile signals</span><span><strong>ML</strong> powered estimate</span><span><strong>1</strong> clear next step</span></div>
            </div>
            <div class="score-orbit"><div class="score-card"><div class="score-card-top"><span>Career readiness</span><span>Live preview</span></div><div class="score-value"><strong>82</strong><span>/ 100</span></div><div class="score-status">Strong candidate signal</div><div class="score-bars"><div class="score-bar"><span>Technical skills</span><i style="--fill: 84%"></i><b>84</b></div><div class="score-bar"><span>Projects</span><i style="--fill: 72%"></i><b>72</b></div><div class="score-bar"><span>DSA practice</span><i style="--fill: 68%"></i><b>68</b></div><div class="score-bar"><span>Experience</span><i style="--fill: 78%"></i><b>78</b></div></div></div></div>
        </section>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="section-intro">
            <div class="eyebrow">Profile analysis</div>
            <h2>The details that make your story legible.</h2>
            <p>Take two minutes to give the model enough context. Every field stays within the shared training schema.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if not MODEL_PATH.exists():
        st.error("The trained pipeline is missing. Run `python train_model.py` first.")
        st.stop()

    profile = collect_profile()
    st.markdown('<div style="height: 0.8rem"></div>', unsafe_allow_html=True)
    if st.button("Analyze job readiness  ->", type="primary", use_container_width=True):
        validation_errors = validate_profile(profile)
        if validation_errors:
            for error in validation_errors:
                st.warning(error)
        else:
            model = load_model()
            input_frame = profile_to_frame(profile)
            prediction = int(model.predict(input_frame)[0])
            placement_probability = float(model.predict_proba(input_frame)[0, 1])
            show_result(prediction, placement_probability)
            show_profile_insights(profile)

    show_how_it_works()
    st.markdown(
        '<div class="footer-line"><span>NEXA / CS-IT PLACEMENT PREDICTOR</span><span>Educational prototype / synthetic development data</span></div>',
        unsafe_allow_html=True,
    )


main()
