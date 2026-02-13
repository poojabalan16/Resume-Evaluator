"""Main Streamlit Application for Resume Evaluator - Beautiful Edition"""

import streamlit as st
import pandas as pd
from datetime import datetime
import os
import sys
import base64

# Add utils to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.resume_parser import extract_text_from_file
from utils.analysis import calculate_match, extract_keywords
from config import APP_NAME, APP_VERSION

# Page configuration
st.set_page_config(
    page_title="AI Resume Evaluator",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful design
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wghtxw=300;400;500;600;700&display=swap');
    
    /* Global Styles */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        font-family: 'Poppins', sans-serif;
    }
    
    /* Main Container */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        animation: fadeInDown 1s ease;
    }
    
    .main-header h1 {
        color: white;
        font-size: 3rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    
    .main-header p {
        color: rgba(255,255,255,0.9);
        font-size: 1.2rem;
        font-weight: 300;
    }
    
    /* Cards */
    .feature-card {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        margin-bottom: 1rem;
        animation: fadeInUp 1s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.15);
    }
    
    .feature-card h3 {
        color: #667eea;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    
    /* Score Card */
    .score-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 20px;
        text-align: center;
        color: white;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
        animation: pulse 2s infinite;
    }
    
    .score-number {
        font-size: 5rem;
        font-weight: 700;
        line-height: 1;
        margin: 1rem 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    
    .score-label {
        font-size: 1.2rem;
        opacity: 0.9;
        font-weight: 300;
    }
    
    /* Keywords Section */
    .keywords-container {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    
    .keyword-badge {
        display: inline-block;
        padding: 0.5rem 1rem;
        margin: 0.3rem;
        border-radius: 50px;
        font-size: 0.9rem;
        font-weight: 500;
        animation: fadeIn 0.5s ease;
    }
    
    .badge-success {
        background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
        color: #1a4731;
    }
    
    .badge-danger {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: #742a2a;
    }
    
    /* Progress Bar */
    .custom-progress {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        height: 10px;
        border-radius: 10px;
        animation: slideIn 1s ease;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: 600;
        padding: 0.75rem 2rem;
        border-radius: 50px;
        border: none;
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
        width: 100%;
        font-size: 1.1rem;
        letter-spacing: 1px;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.5);
    }
    
    /* File Uploader */
    .uploadfile {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        border: 2px dashed #667eea;
        text-align: center;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
        background: white;
        padding: 1rem;
        border-radius: 50px;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        border-radius: 25px;
        font-weight: 600;
        color: #4a5568;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white !important;
    }
    
    /* Animations */
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    @keyframes slideIn {
        from {
            width: 0;
        }
        to {
            width: 100%;
        }
    }
    
    @keyframes pulse {
        0% {
            transform: scale(1);
        }
        50% {
            transform: scale(1.05);
        }
        100% {
            transform: scale(1);
        }
    }
    
    /* Sidebar */
    .css-1d391kg {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .sidebar-content {
        color: white;
        padding: 1rem;
    }
    
    /* Success/Info/Warning Messages */
    .stAlert {
        border-radius: 10px;
        border-left: 5px solid;
        animation: slideIn 0.5s ease;
    }
    
    /* Metrics */
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        transition: transform 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
    }
    
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: #667eea;
    }
    
    .metric-label {
        color: #718096;
        font-size: 0.9rem;
        font-weight: 500;
    }
</style>
""", unsafe_allow_html=True)

def initialize_session_state():
    """Initialize session state variables"""
    if 'resume_text' not in st.session_state:
        st.session_state.resume_text = ""
    if 'jd_text' not in st.session_state:
        st.session_state.jd_text = ""
    if 'analysis_complete' not in st.session_state:
        st.session_state.analysis_complete = False
    if 'analysis_results' not in st.session_state:
        st.session_state.analysis_results = None

def create_metric_card(value, label, icon):
    """Create a beautiful metric card"""
    return f"""
    <div class="metric-card">
        <div style="font-size: 2rem; margin-bottom: 0.5rem;">{icon}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-label">{label}</div>
    </div>
    """

def main():
    """Main application function"""
    initialize_session_state()
    
    # Beautiful Header
    st.markdown("""
    <div class="main-header">
        <h1>🎯 AI Resume Evaluator</h1>
        <p>Optimize your resume for your dream job with AI-powered insights</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Feature Cards in Columns
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h3>📤 Upload</h3>
            <p>Upload your resume in PDF, DOCX, or TXT format</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3>📝 Analyze</h3>
            <p>Paste job description and get instant analysis</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <h3>🎯 Match</h3>
            <p>Get match score and keyword analysis</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="feature-card">
            <h3>💡 Improve</h3>
            <p>Receive personalized suggestions</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Main content with tabs
    tab1, tab2, tab3 = st.tabs(["📝 Upload & Analyze", "📊 Results", "ℹ️ About"])
    
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div style="background: white; padding: 2rem; border-radius: 15px; box-shadow: 0 5px 20px rgba(0,0,0,0.1);">
                <h3 style="color: #667eea; margin-bottom: 1rem;">📎 Upload Resume</h3>
            """, unsafe_allow_html=True)
            
            resume_file = st.file_uploader(
                "Choose your resume file",
                type=["pdf", "docx", "txt"],
                help="Supported formats: PDF, DOCX, TXT",
                key="resume_uploader"
            )
            
            if resume_file:
                with st.spinner("✨ Extracting text from resume..."):
                    st.session_state.resume_text = extract_text_from_file(resume_file)
                
                if st.session_state.resume_text:
                    st.success("✅ Resume uploaded successfully!")
                    
                    # Resume preview
                    with st.expander("📄 View extracted text"):
                        st.text_area(
                            "Resume content",
                            st.session_state.resume_text[:500] + "..." if len(st.session_state.resume_text) > 500 else st.session_state.resume_text,
                            height=150,
                            disabled=True
                        )
                    
                    # Word count
                    words = len(st.session_state.resume_text.split())
                    st.info(f"📊 **{words}** words in your resume")
            
            st.markdown("</div>", unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div style="background: white; padding: 2rem; border-radius: 15px; box-shadow: 0 5px 20px rgba(0,0,0,0.1);">
                <h3 style="color: #667eea; margin-bottom: 1rem;">📝 Job Description</h3>
            """, unsafe_allow_html=True)
            
            jd_input_method = st.radio(
                "Input method",
                ["📋 Paste text", "📁 Upload file"],
                horizontal=True
            )
            
            if jd_input_method == "📋 Paste text":
                st.session_state.jd_text = st.text_area(
                    "Paste job description here",
                    height=200,
                    placeholder="Copy and paste the complete job description..."
                )
            else:
                jd_file = st.file_uploader(
                    "Upload job description",
                    type=["pdf", "docx", "txt"],
                    key="jd_upload"
                )
                if jd_file:
                    st.session_state.jd_text = extract_text_from_file(jd_file)
            
            if st.session_state.jd_text:
                jd_words = len(st.session_state.jd_text.split())
                st.info(f"📊 **{jd_words}** words in job description")
            
            st.markdown("</div>", unsafe_allow_html=True)
        
        # Analyze button
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            analyze_button = st.button(
                "🚀 ANALYZE RESUME",
                use_container_width=True,
                type="primary"
            )
        
        # Perform analysis
        if analyze_button:
            if st.session_state.resume_text and st.session_state.jd_text:
                with st.spinner("🔍 Analyzing your resume against job requirements..."):
                    results = calculate_match(
                        st.session_state.resume_text,
                        st.session_state.jd_text
                    )
                    st.session_state.analysis_results = results
                    st.session_state.analysis_complete = True
                    st.balloons()
            else:
                st.error("⚠️ Please upload both resume and job description")
    
    with tab2:
        if st.session_state.analysis_complete and st.session_state.analysis_results:
            results = st.session_state.analysis_results
            
            st.markdown("## 📊 Your Analysis Results")
            
            # Score card
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                score_color = "#4CAF50" if results['score'] >= 70 else "#FF9800" if results['score'] >= 50 else "#F44336"
                st.markdown(f"""
                <div class="score-card" style="background: linear-gradient(135deg, {score_color} 0%, #764ba2 100%);">
                    <div class="score-label">Match Score</div>
                    <div class="score-number">{results['score']}%</div>
                    <div class="score-label">
                        {'🌟 Excellent Match!' if results['score'] >= 70 else '📈 Good Match!' if results['score'] >= 50 else '🎯 Needs Improvement'}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            # Metrics
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown(create_metric_card(
                    len(results['matched_keywords']),
                    "Matched Keywords",
                    "✅"
                ), unsafe_allow_html=True)
            
            with col2:
                st.markdown(create_metric_card(
                    len(results['missing_keywords']),
                    "Missing Keywords",
                    "❌"
                ), unsafe_allow_html=True)
            
            with col3:
                categories = len(results.get('skill_gaps', {}))
                st.markdown(create_metric_card(
                    categories,
                    "Skill Categories",
                    "📚"
                ), unsafe_allow_html=True)
            
            with col4:
                st.markdown(create_metric_card(
                    len(results['suggestions']),
                    "Suggestions",
                    "💡"
                ), unsafe_allow_html=True)
            
            # Keywords comparison
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("""
                <div class="keywords-container">
                    <h3 style="color: #4CAF50; margin-bottom: 1rem;">✅ Strong Matches</h3>
                """, unsafe_allow_html=True)
                
                if results['matched_keywords']:
                    keywords_html = ""
                    for kw in results['matched_keywords'][:15]:
                        keywords_html += f'<span class="keyword-badge badge-success">✓ {kw}</span>'
                    st.markdown(keywords_html, unsafe_allow_html=True)
                else:
                    st.info("No strong keyword matches found")
                
                st.markdown("</div>", unsafe_allow_html=True)
            
            with col2:
                st.markdown("""
                <div class="keywords-container">
                    <h3 style="color: #F44336; margin-bottom: 1rem;">❌ Missing Keywords</h3>
                """, unsafe_allow_html=True)
                
                if results['missing_keywords']:
                    keywords_html = ""
                    for kw in results['missing_keywords'][:15]:
                        keywords_html += f'<span class="keyword-badge badge-danger">✗ {kw}</span>'
                    st.markdown(keywords_html, unsafe_allow_html=True)
                else:
                    st.success("No missing keywords - Excellent!")
                
                st.markdown("</div>", unsafe_allow_html=True)
            
            # Skill gaps
            if results.get('skill_gaps'):
                st.markdown("## 🎓 Skill Gap Analysis")
                cols = st.columns(len(results['skill_gaps']))
                for i, (category, skills) in enumerate(results['skill_gaps'].items()):
                    with cols[i % len(cols)]:
                        with st.expander(f"**{category.title()}** ({len(skills)} skills)"):
                            for skill in skills:
                                st.markdown(f"- {skill}")
            
            # Suggestions
            st.markdown("## 💡 Improvement Suggestions")
            for i, suggestion in enumerate(results['suggestions'], 1):
                st.info(f"{i}. {suggestion}")
            
            # Download report button
            if st.button("📥 Download Analysis Report"):
                report = f"""
RESUME ANALYSIS REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

MATCH SCORE: {results['score']}%

SUMMARY:
- Matched Keywords: {len(results['matched_keywords'])}
- Missing Keywords: {len(results['missing_keywords'])}
- Skill Categories: {len(results.get('skill_gaps', {}))}

TOP MATCHES:
{chr(10).join(['- ' + kw for kw in results['matched_keywords'][:5]])}

CRITICAL MISSING SKILLS:
{chr(10).join(['- ' + kw for kw in results['missing_keywords'][:5]])}

SUGGESTIONS:
{chr(10).join([f"{i+1}. {s}" for i, s in enumerate(results['suggestions'])])}

---
Generated by AI Resume Evaluator
                """
                st.download_button(
                    label="📄 Download as TXT",
                    data=report,
                    file_name=f"resume_analysis_{datetime.now().strftime('%Y%m%d')}.txt",
                    mime="text/plain"
                )
        else:
            st.markdown("""
            <div style="text-align: center; padding: 3rem; background: white; border-radius: 15px;">
                <h3 style="color: #667eea;">📊 No Analysis Yet</h3>
                <p>Upload your resume and job description in the Upload tab to see results!</p>
            </div>
            """, unsafe_allow_html=True)
    
    with tab3:
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown("""
            <div style="background: white; padding: 2rem; border-radius: 15px;">
                <h3 style="color: #667eea;">🎯 About This Tool</h3>
                <p>The AI Resume Evaluator helps you optimize your resume for specific job applications using advanced NLP and machine learning.</p>
                
                <h4 style="color: #667eea; margin-top: 1.5rem;">✨ Features</h4>
                <ul style="list-style-type: none; padding: 0;">
                    <li style="margin: 0.5rem 0;">✅ Smart resume parsing (PDF, DOCX, TXT)</li>
                    <li style="margin: 0.5rem 0;">✅ AI-powered keyword extraction</li>
                    <li style="margin: 0.5rem 0;">✅ Match scoring with TF-IDF</li>
                    <li style="margin: 0.5rem 0;">✅ Skill gap analysis</li>
                    <li style="margin: 0.5rem 0;">✅ Personalized suggestions</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div style="background: white; padding: 2rem; border-radius: 15px;">
                <h3 style="color: #667eea;">🚀 How It Works</h3>
                <ol style="list-style-type: none; padding: 0;">
                    <li style="margin: 1rem 0;">
                        <span style="background: #667eea; color: white; width: 25px; height: 25px; display: inline-block; text-align: center; border-radius: 50%; margin-right: 10px;">1</span>
                        Upload your resume
                    </li>
                    <li style="margin: 1rem 0;">
                        <span style="background: #667eea; color: white; width: 25px; height: 25px; display: inline-block; text-align: center; border-radius: 50%; margin-right: 10px;">2</span>
                        Paste job description
                    </li>
                    <li style="margin: 1rem 0;">
                        <span style="background: #667eea; color: white; width: 25px; height: 25px; display: inline-block; text-align: center; border-radius: 50%; margin-right: 10px;">3</span>
                        Get instant analysis
                    </li>
                    <li style="margin: 1rem 0;">
                        <span style="background: #667eea; color: white; width: 25px; height: 25px; display: inline-block; text-align: center; border-radius: 50%; margin-right: 10px;">4</span>
                        Improve your resume
                    </li>
                </ol>
                
                <h4 style="color: #667eea; margin-top: 1.5rem;">📊 Technology</h4>
                <p>Built with Streamlit, spaCy, scikit-learn, and modern CSS animations for a smooth user experience.</p>
            </div>
            """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()