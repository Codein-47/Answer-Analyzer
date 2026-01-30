
import streamlit as st
from src.pipeline import full_evaluation

st.set_page_config(page_title="Exam Answer Analyzer", layout="wide")
st.title(" Exam Answer Quality Analyzer")

tab1, tab2, tab3 = st.tabs(["Evaluate", "Rubric", "Model Info"])

with tab1:
    m = st.text_area("Model Answer", height=200)
    s = st.text_area("Student Answer", height=200)
    if st.button("Evaluate"):
        st.json(full_evaluation(m, s))

with tab2:
    st.markdown("Semantic 40% <br> Coverage 30% <br> Grammar 20% <br> Depth 10%", unsafe_allow_html=True)

with tab3:
    st.markdown("Uses DistilBERT (Small Language Model)")
