import streamlit as st
from frontend.api_client import get
st.set_page_config(page_title='News Claim Assessment',page_icon='🧭',layout='wide')
st.title('Explainable News Claim Assessment')
st.warning('Decision support only. A model prediction is not independent verification of factual truth.')
st.markdown('''### Project overview
This local application demonstrates six-class claim classification, model explanations, dataset analytics and educational fact-checking guidance. Outputs reflect patterns in the supplied labelled dataset and may be wrong or context-sensitive.

**Business problem:** help moderation teams and readers triage claims for further review while making uncertainty and limitations visible.

**Research objectives:** examine claim and topic patterns; compare NLP baselines; evaluate context features; assess reliability, interpretability and efficiency; demonstrate quiz-based learning and session-only human–AI comparison.

Use the pages in the sidebar to assess a claim, inspect actual experiment outputs, try the quiz and review mitigation guidance. Verify important claims with primary sources and independent fact-checkers.''')
try:
 h=get('/health'); st.metric('Backend',h['status']); st.metric('Model loaded','Yes' if h['model_loaded'] else 'No')
except Exception as exc: st.error(f'Backend unavailable: {exc}. Start it with: uvicorn backend.main:app --reload')
st.subheader('System flow')
st.code('Supplied data → quality audit → group-aware split → TF-IDF and topic features → validation selection → held-out evaluation → FastAPI → Streamlit')
