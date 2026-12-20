import json
import os
import re
import html
from typing import List, Tuple

import streamlit as st
import streamlit.components.v1 as components
from groq import Groq
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


# ----------------------------- Page setup -----------------------------
st.set_page_config(
    page_title="MindBridge AI | Mental Wellness Companion",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');
    :root { --ink:#18243a; --muted:#718096; --teal:#12b8a6; --violet:#7657e8; }
    html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
    .stApp { background: radial-gradient(circle at 88% 5%, rgba(118,87,232,.10), transparent 26%),
             radial-gradient(circle at 5% 20%, rgba(18,184,166,.10), transparent 28%), #f7f9fd; }
    [data-testid="stSidebar"] { background:linear-gradient(180deg,#14253e 0%,#203c5b 100%); }
    [data-testid="stSidebar"] * { color:#f5f8ff !important; }
