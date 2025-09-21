import streamlit as st
from back import analyze_legal_case

st.set_page_config(page_title="JusticeAI Pakistan", layout="wide")


st.markdown("""
<style>
body, .stApp {
    background-image: url('https://ercevskoe-r29.gosweb.gosuslugi.ru/netcat_files/37/45/femida.jpg');
    background-size: cover;
    background-repeat: no-repeat;
    background-position: center center;
    font-family: 'Georgia', serif;
    
}
body::before {
    content: "";
    position: fixed;
    top: 0; left: 0; right: 0; bottom: 0;
    background: rgba(0,0,0,0.1);
    z-index: -1;
}
.header-bar {
    width: 100vw;
    height: 75px;
    background: linear-gradient(90deg, rgba(22,24,34,0.93) 0%, rgba(67,70,82,0.77) 100%);
    position: fixed;
    top: 0;
    left: 0;
    z-index: 101;
    box-shadow: 0 2px 16px 0 rgba(22,24,34,0.12);
}
.header-content {
    max-width: 1090px;
    margin: 0 auto;
    display: flex;
    justify-content: center;
    align-items: center;
    height: 75px;
}
.logo {
    font-size: 20px;
    font-weight: bold;
    color: #fff2cc;
    margin-right: 14px;
    vertical-align: middle;
    letter-spacing: 1px;
}
.app-title {
    font-size: 26px;
    font-weight: bold;
    color: #fff;
    font-family: 'Georgia', serif;
    vertical-align: middle;
    letter-spacing: 0.5px;
}
.lang-dd {
    position: absolute;
    right: 32px;
    top: 18px;
    background: linear-gradient(135deg, #8B4513 0%, #DAA520 100%);
    color: #fff;
    font-family: 'Georgia', serif;
    font-size: 14px;
    border: none;
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: 700;
    box-shadow: 0 2px 8px 0 rgba(22,24,34,0.15);
    cursor: pointer;
    transition: all 0.3s ease;
    z-index: 103;
    min-width: 80px;
    text-align: center;
}
.lang-dd:hover {
    background: linear-gradient(135deg, #A0522D 0%, #F4A460 100%);
    transform: translateY(-1px);
    box-shadow: 0 3px 12px 0 rgba(22,24,34,0.25);
}
.box-shadow-panel {
    background: rgba(31,32,34,0.69);
    box-shadow: 0 2px 16px rgba(22,24,34,0.28);
    border-radius: 22px;
    padding: 34px 36px 31px 36px;
    margin-top: 50px;
    margin-bottom: 25px;
    color: #fffdf7;
    font-family: 'Georgia', serif;
    max-width: 900px;
    margin-left: auto;
    margin-right: auto;
}
.box-shadow-panel-2 {
    background: rgba(31,32,34,0.75);
    box-shadow: 0 4px 20px rgba(22,24,34,0.35);
    border-radius: 22px;
    padding: 32px 40px 35px 40px;
    margin-bottom: 20px;
    color: #fffdf7;
    font-family: 'Georgia', serif;
    margin-left: auto;
    margin-right: auto;
    max-width: 900px;
    border: 1px solid rgba(177, 149, 100, 0.2);
}
.input-area {
    background: linear-gradient(90deg, rgba(22,24,34,0.93) 0%, rgba(67,70,82,0.77) 100%);   /* reduced opacity from 0.18 to 0.1 for more transparency */
    color: #ffffeb !important;
    border: 1px solid #fff1d1;
    font-size: 17px;
    font-family: 'Georgia', serif;
    padding: 13px 14px;
    border-radius: 12px;
    min-height: 140px;  /* increased height for longer rectangle */
    max-width: 700px;   /* decreased max width */
    width: 70%;         /* you can adjust percentage width */
    margin-bottom: 25px;
    resize: none;
}
.stTextArea > div > textarea {
    background: linear-gradient(90deg, rgba(22,24,34,0.93) 0%, rgba(67,70,82,0.77) 100%); /* dark transparent bg */
    color: #ffffff !important;                    /* white font */
    font-family: 'Georgia', serif !important;
    font-size: 16px !important;
    border: 1px solid rgba(177, 149, 100, 0.3) !important; /* subtle border */
    border-radius: 12px !important;
    padding: 15px !important;
    box-shadow: inset 0 2px 8px rgba(0, 0, 0, 0.1) !important; /* inset shadow */
    resize: none !important;
}

.button-row {
    display: flex;
    gap: 18px;
}
.action-btn {
    background: linear-gradient(135deg, #8B4513 0%, #DAA520 100%);
    font-family: 'Georgia', serif;
    font-weight: 700;
    color: #2F1B14;
    border: none;
    border-radius: 12px;
    padding: 12px 35px;
    font-size: 17px;
    margin-right: 8px;
    box-shadow: 0 3px 12px 0 rgba(22,24,34,0.25);
    cursor: pointer;
    transition: all 0.3s ease;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    width: 100%;
    margin-top: 10px;
}
.action-btn:hover {
    background: linear-gradient(135deg, #A0522D 0%, #F4A460 100%);
    color: #2F1B14;
    transform: translateY(-2px);
    box-shadow: 0 5px 18px 0 rgba(22,24,34,0.35);
}
.clear-btn {
    background: #877246;
    font-family: 'Georgia', serif;
    font-weight: 700;
    color: #fff;
    border: none;
    border-radius: 8px;
    padding: 10px 30px;
    font-size: 16px;
    box-shadow: 0 1px 7px 0 rgba(22,24,34,0.11);
    cursor: pointer;
    transition: all 0.19s;
}
.clear-btn:hover {
    background: #b19564;
    color: #22220f;
}
.title-icon {
    margin-right: 9px;
    color: #fff2cc;
    font-size: 27px;
    vertical-align: middle;
}
.section-title {
    font-size: 29px;
    font-weight: 900;
    color: #fffdf7;
    font-family: 'Georgia', serif;
    letter-spacing: 0.7px;
    margin-bottom: 8px;
    display: flex;
    align-items: center;
}
.section-desc {
    font-size: 17px;
    color: #e6dec1;
    margin-bottom: 21px;
    font-family: 'Georgia', serif;
    font-weight: 400;
    letter-spacing: 0.18px;
}
.legal-analysis-title {
    font-size: 27px;
    font-weight: 900;
    color: #fffdf7;
    font-family: 'Georgia', serif;
    display: flex;
    align-items: center;
    letter-spacing: 0.2px;
    margin-bottom: 12px;
}
.legal-analysis-area {
    color: #ffffff;
    font-size: 18px;
    font-family: 'Georgia', serif;
    font-weight: 400;
    line-height: 1.6;
    margin-bottom: 6px;
    background: rgba(255, 255, 255, 0.05);
    padding: 20px;
    border-radius: 12px;
    border-left: 4px solid #b19564;
    white-space: pre-wrap;
    word-wrap: break-word;
}
.example-cases-dropdown {
    background: rgba(31,32,34,0.42);
    color: #fffdf7;
    font-family: 'Georgia', serif;
    font-size: 17px;
    border: none;
    border-radius: 14px;
    padding: 17px 24px;
    box-shadow: 0 2px 8px 0 rgba(22,24,34,0.12);
    width: 100%;
    margin-bottom: 6px;
    cursor: pointer;
    font-weight: 700;
    transition: background 0.16s;
    display: flex;
    align-items: center;
}
.example-cases-dropdown:hover {
    background: rgba(31,32,34,0.59);
}
.dropdown-arrow {
    margin-left: 13px;
    color: #ffefb8;
    font-size: 21px;
}
.disclaimer {
    position: fixed;
    bottom: 18px;
    left: 0;
    width: 100vw;
    text-align: center;
    color: #e6dec1;
    font-size: 13px;
    font-family: 'Georgia', serif;
    padding-bottom: 2px;
    z-index: 97;
    opacity: 0.97;
}
.urdu-disclaimer {
    font-size: 12px;
    color: #e6dec1;
    margin-top: 2px;
    font-family: 'Noto Nastaliq Urdu', serif;
}
.analysis-content {
    background: rgba(255, 255, 255, 0.08);
    padding: 25px;
    border-radius: 15px;
    border: 1px solid rgba(177, 149, 100, 0.3);
    margin-top: 15px;
    box-shadow: inset 0 2px 8px rgba(0, 0, 0, 0.1);
}
.analysis-section {
    margin-bottom: 20px;
    padding: 15px;
    background: rgba(177, 149, 100, 0.1);
    border-radius: 10px;
    border-left: 3px solid #b19564;
}
.analysis-section h3 {
    color: #fff2cc;
    margin-bottom: 10px;
    font-size: 20px;
}
.analysis-section p {
    color: #ffffff;
    line-height: 1.7;
    margin-bottom: 8px;
}
</style>
""", unsafe_allow_html=True)


# Language selector in header (hidden from main area)
language = st.selectbox("Language", options=["English", "Urdu"], index=0, key="header_lang", label_visibility="collapsed")

# Header bar
st.markdown("""
<div class="header-bar">
    <div class="header-content">
        <span class="logo">&#9876;</span>
        <span class="app-title">JusticeAI Pakistan</span>
        <div class="lang-dd">
            <span>English ▼</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


st.markdown("<br><br><br>", unsafe_allow_html=True)


# Input Section
st.markdown("""
<div class="box-shadow-panel">
    <div class="section-title">
        <span class="title-icon">⚖️</span> Describe Your Legal Situation
    </div>
    <div class="section-desc">
        Enter your query below. Our AI will provide an analysis and a step-by-step action plan.
    </div>
</div>
""", unsafe_allow_html=True)

# Real Streamlit widgets (hidden but styled container around them)
user_input = st.text_area("Explain your legal issue in detail...", height=80, max_chars=1000, label_visibility="collapsed")


# Initialize session state for analysis result
if 'analysis_result' not in st.session_state:
    st.session_state.analysis_result = ""

# Analyze button directly under query box
st.markdown("""
<style>
    div.stButton > button#analyze_btn {
        background-color: #b19564;
        color: #22220f;
        font-weight: 700;
        font-family: 'Georgia', serif;
        border-radius: 8px;
        padding: 10px 30px;
        font-size: 16px;
        box-shadow: 0 1px 7px 0 rgba(22,24,34,0.11);
        transition: all 0.19s;
    }
    div.stButton > button#analyze_btn:hover {
        background-color: #d3ba7a;
        color: #22220f;
    }
</style>
""", unsafe_allow_html=True)

if st.button("⚙️ Analyze Case & Get Action Plan", key="analyze_btn"):
    st.session_state.analysis_result = analyze_legal_case(user_input, language)


# Clear button
if st.button("Clear", key="clear_btn"):
    st.session_state.analysis_result = ""
    st.rerun()


# Legal Analysis Section
with st.container():
    st.markdown(f"""
    <div class="box-shadow-panel-2">
        <div class="legal-analysis-title">
            <span class="title-icon">&#128161;</span> Legal Analysis &amp; Action Plan
        </div>
        <div class="analysis-content">
            <div class="legal-analysis-area">
                {st.session_state.analysis_result if st.session_state.analysis_result else "Your analysis and action plan will appear here."}
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# Example cases
with st.container():
    st.markdown("""
    <div class="box-shadow-panel-2" style="margin-bottom:43px;">
        <div class="example-cases-dropdown">
            <span class="title-icon">&#128161;</span> Example Cases /  مثالی کیسز
            <span class="dropdown-arrow">&#9662;</span>
        </div>
    </div>
    """, unsafe_allow_html=True)


# Disclaimer
