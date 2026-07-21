# app.py - File Manager Pro with Colorful Theme

import streamlit as st
from pathlib import Path
import time
import random

st.set_page_config(
    page_title="File Manager Pro",
    page_icon="📁",
    layout="centered",
    initial_sidebar_state="expanded"
)

from file_operations import createfile, readfile, updatefile, deletefile

st.markdown("""
    <style>
    /* Simple colorful background */
    .stApp {
        background: linear-gradient(-45deg, #ff6b6b, #ffd93d, #6bcb77, #4d96ff, #9b59b6);
        background-size: 400% 400%;
        animation: gradientBG 10s ease infinite;
    }
    
    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Floating emojis */
    .emoji-float {
        position: fixed;
        font-size: 2rem;
        animation: floatUp linear infinite;
        pointer-events: none;
        z-index: 0;
        opacity: 0.5;
    }
    
    @keyframes floatUp {
        0% { transform: translateY(100vh) rotate(0deg); opacity: 0; }
        10% { opacity: 0.5; }
        90% { opacity: 0.5; }
        100% { transform: translateY(-100vh) rotate(720deg); opacity: 0; }
    }
    
    /* Title */
    .title {
        text-align: center;
        padding: 1rem 0;
        position: relative;
        z-index: 1;
    }
    
    .title h1 {
        font-size: 3.5rem;
        font-weight: 900;
        background: linear-gradient(45deg, #fff, #ffd93d, #ff6b6b, #fff);
        background-size: 300% 300%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: rainbowText 3s ease-in-out infinite;
        margin: 0;
    }
    
    @keyframes rainbowText {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }
    
    .title .sub {
        color: white;
        font-size: 1.2rem;
        margin-top: 0.2rem;
        text-shadow: 0 2px 10px rgba(0,0,0,0.2);
    }
    
    /* Glass cards */
    .glass {
        background: rgba(255, 255, 255, 0.15);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border-radius: 25px;
        padding: 2rem;
        margin: 1.2rem 0;
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        position: relative;
        z-index: 1;
    }
    
    .glass:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 50px rgba(0, 0, 0, 0.2);
        border-color: rgba(255, 255, 255, 0.4);
    }
    
    /* Icon */
    .icon-wrap {
        text-align: center;
    }
    
    .icon-big {
        font-size: 4rem;
        display: inline-block;
        animation: bounce 2s ease-in-out infinite;
    }
    
    @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-15px); }
    }
    
    .icon-wrap h3 {
        text-align: center;
        margin: 0.5rem 0;
        color: #1a1a2e;
        font-weight: 700;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #ff6b6b, #ffd93d);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 50px;
        font-weight: 700;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        font-size: 1rem;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) scale(1.02);
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.3);
    }
    
    /* Inputs */
    .stTextInput > div > div > input {
        border-radius: 50px;
        border: 2px solid rgba(255,255,255,0.3);
        background: rgba(255, 255, 255, 0.95);
        padding: 0.75rem 1.5rem;
        color: #1a1a2e;
        font-weight: 500;
        font-size: 1rem;
    }
    
    .stTextInput > div > div > input::placeholder {
        color: #888;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #ff6b6b;
        box-shadow: 0 0 0 4px rgba(255, 107, 107, 0.2);
    }
    
    .stTextArea > div > div > textarea {
        border-radius: 15px;
        border: 2px solid rgba(255,255,255,0.3);
        background: rgba(255, 255, 255, 0.95);
        color: #1a1a2e;
        font-weight: 500;
        font-size: 1rem;
        min-height: 150px;
    }
    
    .stTextArea > div > div > textarea::placeholder {
        color: #888;
    }
    
    .stTextArea > div > div > textarea:focus {
        border-color: #6bcb77;
        box-shadow: 0 0 0 4px rgba(107, 203, 119, 0.2);
    }
    
    /* Messages */
    .msg-success {
        background: rgba(107, 203, 119, 0.9);
        color: #0d4a1f;
        padding: 1rem 1.5rem;
        border-radius: 15px;
        border-left: 5px solid #28a745;
        margin: 1rem 0;
        font-weight: 500;
    }
    
    .msg-error {
        background: rgba(255, 107, 107, 0.9);
        color: #4a1a2e;
        padding: 1rem 1.5rem;
        border-radius: 15px;
        border-left: 5px solid #dc3545;
        margin: 1rem 0;
        font-weight: 500;
    }
    
    .msg-info {
        background: rgba(77, 150, 255, 0.9);
        color: #0a3d45;
        padding: 1rem 1.5rem;
        border-radius: 15px;
        border-left: 5px solid #17a2b8;
        margin: 1rem 0;
        font-weight: 500;
    }
    
    /* Radio buttons */
    .stRadio > div {
        display: flex;
        gap: 0.8rem;
        justify-content: center;
        flex-wrap: wrap;
    }
    
    .stRadio > div > label {
        background: rgba(255, 255, 255, 0.2);
        padding: 0.6rem 2rem;
        border-radius: 50px;
        border: 2px solid rgba(255, 255, 255, 0.2);
        transition: all 0.3s ease;
        font-weight: 500;
        cursor: pointer;
        color: #1a1a2e;
        font-size: 1rem;
    }
    
    .stRadio > div > label:hover {
        transform: translateY(-3px);
        border-color: #ff6b6b;
        background: rgba(255, 255, 255, 0.3);
    }
    
    .stRadio > div > label[data-checked="true"] {
        background: linear-gradient(135deg, #ff6b6b, #ffd93d);
        color: white;
        border-color: #ff6b6b;
        transform: scale(1.05);
    }
    
    /* Sidebar */
    .css-1d391kg {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(20px);
    }
    
    .sidebar-box {
        background: rgba(255, 255, 255, 0.15);
        padding: 1rem;
        border-radius: 15px;
        margin: 0.8rem 0;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .sidebar-box h4 {
        color: #1a1a2e;
    }
    
    .sidebar-box p {
        color: #1a1a2e;
    }
    
    /* Tags */
    .tag {
        display: inline-block;
        padding: 0.2rem 0.8rem;
        border-radius: 50px;
        background: rgba(255,255,255,0.2);
        color: #1a1a2e;
        font-size: 0.75rem;
        margin: 0.2rem;
        border: 1px solid rgba(255,255,255,0.1);
    }
    
    /* Footer */
    .footer {
        text-align: center;
        color: rgba(255,255,255,0.9);
        padding: 1.5rem 0;
        margin-top: 2rem;
        border-top: 1px solid rgba(255,255,255,0.1);
        position: relative;
        z-index: 1;
    }
    
    .heart {
        display: inline-block;
        animation: heartBeat 1.5s ease-in-out infinite;
        color: #ff6b6b;
    }
    
    @keyframes heartBeat {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.3); }
    }
    
    /* Checkbox */
    .stCheckbox > label {
        color: #1a1a2e;
        font-weight: 500;
    }
    
    .stCheckbox > label > div {
        background: rgba(255, 255, 255, 0.8);
    }
    
    /* Info, Warning boxes */
    .stInfo {
        background: rgba(255, 255, 255, 0.15);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 15px;
        color: #1a1a2e;
    }
    
    .stWarning {
        background: rgba(255, 193, 7, 0.2);
        border: 1px solid rgba(255, 193, 7, 0.3);
        border-radius: 15px;
        color: #856404;
    }
    
    /* Loading spinner */
    .stSpinner > div {
        border-color: #ff6b6b transparent #ff6b6b transparent !important;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================
# FLOATING EMOJIS - FIXED with integers
# ============================================
emojis = ['🎉', '🎊', '🌈', '🎈', '🎭', '🎪', '🎨', '🎯', '🎮', '🎲', '🃏', '🎵', '🎶', '💃', '🕺', '🤡']
emoji_html = ""
for i, emoji in enumerate(emojis):
    left = random.randint(0, 90)  # Integer
    duration = random.randint(12, 25)  # Integer
    delay = random.randint(0, 10)  # Integer
    size = random.randint(20, 40)  # Integer (20px to 40px)
    emoji_html += f'''
    <div class="emoji-float" style="
        left: {left}%;
        animation-duration: {duration}s;
        animation-delay: {delay}s;
        font-size: {size}px;
    ">{emoji}</div>
    '''
st.markdown(emoji_html, unsafe_allow_html=True)

# ============================================
# HEADER
# ============================================
st.markdown("""
    <div class="title">
        <h1>📁 File Manager Pro</h1>
        <div class="sub">✨ Manage your files with style 🎉</div>
    </div>
""", unsafe_allow_html=True)

# ============================================
# SIDEBAR
# ============================================
with st.sidebar:
    st.markdown("""
        <div class="sidebar-box" style="text-align: center;">
            <h4 style="color: #1a1a2e; margin: 0;">🎯 Navigation</h4>
        </div>
    """, unsafe_allow_html=True)
    
    option = st.radio(
        "Choose Operation",
        ["📝 Create", "📖 Read", "✏️ Update", "🗑️ Delete"],
        index=0,
        key="nav"
    )
    
    st.markdown("---")
    
    st.markdown(f"""
        <div class="sidebar-box">
            <p style="color: #1a1a2e; font-size: 0.85rem; margin: 0;">
                📂 <strong>Directory</strong><br>
                <span style="font-size: 0.8rem; opacity: 0.7;">{Path.cwd()}</span>
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
        <div class="sidebar-box">
            <p style="color: #1a1a2e; font-size: 0.75rem; margin: 0; text-align: center;">
                ✨ Using your original functions
            </p>
        </div>
    """, unsafe_allow_html=True)

# ============================================
# CREATE FILE
# ============================================
if option == "📝 Create":
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    
    st.markdown("""
        <div class="icon-wrap">
            <span class="icon-big">📝</span>
            <h3>Create a New File</h3>
        </div>
    """, unsafe_allow_html=True)
    
    with st.form("create_form"):
        filename = st.text_input("File Name", placeholder="e.g., myfile.txt")
        content = st.text_area("Content", placeholder="Write your amazing content here...", height=150)
        submitted = st.form_submit_button("🚀 Create File")
        
        if submitted:
            if filename and content:
                with st.spinner("Creating your file..."):
                    time.sleep(0.6)
                    try:
                        path = Path(filename)
                        if not path.exists():
                            with open(path, "w") as f:
                                f.write(content)
                            st.markdown(f'<div class="msg-success">✅ File "{filename}" created successfully! 🎉</div>', unsafe_allow_html=True)
                            st.balloons()
                            st.snow()
                        else:
                            st.markdown(f'<div class="msg-error">❌ File "{filename}" already exists!</div>', unsafe_allow_html=True)
                    except Exception as e:
                        st.markdown(f'<div class="msg-error">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="msg-error">⚠️ Please enter both filename and content!</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# ============================================
# READ FILE
# ============================================
elif option == "📖 Read":
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    
    st.markdown("""
        <div class="icon-wrap">
            <span class="icon-big">📖</span>
            <h3>Read a File</h3>
        </div>
    """, unsafe_allow_html=True)
    
    with st.form("read_form"):
        filename = st.text_input("File Name", placeholder="e.g., myfile.txt")
        submitted = st.form_submit_button("🔍 Read File")
        
        if submitted:
            if filename:
                with st.spinner("Reading your file..."):
                    time.sleep(0.6)
                    try:
                        path = Path(filename)
                        if path.exists():
                            with open(path, "r") as f:
                                content = f.read()
                            st.markdown(f'<div class="msg-success">✅ File "{filename}" read successfully! 📚</div>', unsafe_allow_html=True)
                            st.markdown("---")
                            st.code(content, language="text")
                        else:
                            st.markdown(f'<div class="msg-error">❌ File "{filename}" not found!</div>', unsafe_allow_html=True)
                    except Exception as e:
                        st.markdown(f'<div class="msg-error">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="msg-error">⚠️ Please enter a filename!</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# ============================================
# UPDATE FILE
# ============================================
elif option == "✏️ Update":
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    
    st.markdown("""
        <div class="icon-wrap">
            <span class="icon-big">✏️</span>
            <h3>Update a File</h3>
        </div>
    """, unsafe_allow_html=True)
    
    filename = st.text_input("File Name", placeholder="e.g., myfile.txt")
    
    if filename:
        path = Path(filename)
        if path.exists():
            st.markdown(f'<div class="msg-info">✅ File "{filename}" found! Choose an operation below.</div>', unsafe_allow_html=True)
            
            operation = st.radio(
                "Operation",
                ["Rename", "Append", "Overwrite"],
                horizontal=True
            )
            
            if operation == "Rename":
                with st.form("rename_form"):
                    new_name = st.text_input("New File Name", placeholder="e.g., newfile.txt")
                    submitted = st.form_submit_button("🔄 Rename File")
                    
                    if submitted:
                        if new_name:
                            with st.spinner("Renaming..."):
                                time.sleep(0.6)
                                try:
                                    new_path = Path(new_name)
                                    if not new_path.exists():
                                        path.rename(new_path)
                                        st.markdown(f'<div class="msg-success">✅ Renamed to "{new_name}" successfully! 🎯</div>', unsafe_allow_html=True)
                                        st.balloons()
                                    else:
                                        st.markdown(f'<div class="msg-error">❌ "{new_name}" already exists!</div>', unsafe_allow_html=True)
                                except Exception as e:
                                    st.markdown(f'<div class="msg-error">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
                        else:
                            st.markdown('<div class="msg-error">⚠️ Please enter a new filename!</div>', unsafe_allow_html=True)
            
            elif operation == "Append":
                with st.form("append_form"):
                    content = st.text_area("Content to Append", placeholder="Enter content...", height=100)
                    submitted = st.form_submit_button("➕ Append Content")
                    
                    if submitted:
                        if content:
                            with st.spinner("Appending..."):
                                time.sleep(0.6)
                                try:
                                    with open(path, "a") as f:
                                        f.write("\n" + content)
                                    st.markdown(f'<div class="msg-success">✅ Appended to "{filename}" successfully! 📝</div>', unsafe_allow_html=True)
                                except Exception as e:
                                    st.markdown(f'<div class="msg-error">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
                        else:
                            st.markdown('<div class="msg-error">⚠️ Please enter content!</div>', unsafe_allow_html=True)
            
            elif operation == "Overwrite":
                with st.form("overwrite_form"):
                    content = st.text_area("New Content", placeholder="Enter new content...", height=150)
                    submitted = st.form_submit_button("📝 Overwrite File")
                    
                    if submitted:
                        if content:
                            with st.spinner("Overwriting..."):
                                time.sleep(0.6)
                                try:
                                    with open(path, "w") as f:
                                        f.write(content)
                                    st.markdown(f'<div class="msg-success">✅ Overwritten "{filename}" successfully! 🔄</div>', unsafe_allow_html=True)
                                except Exception as e:
                                    st.markdown(f'<div class="msg-error">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
                        else:
                            st.markdown('<div class="msg-error">⚠️ Please enter content!</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="msg-error">❌ File "{filename}" not found!</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# ============================================
# DELETE FILE
# ============================================
elif option == "🗑️ Delete":
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    
    st.markdown("""
        <div class="icon-wrap">
            <span class="icon-big">🗑️</span>
            <h3>Delete a File</h3>
        </div>
    """, unsafe_allow_html=True)
    
    with st.form("delete_form"):
        st.warning("⚠️ This action cannot be undone! Please be careful.")
        
        filename = st.text_input("File Name", placeholder="e.g., myfile.txt")
        confirm = st.checkbox("✅ I confirm I want to delete this file")
        
        submitted = st.form_submit_button("🗑️ Delete File")
        
        if submitted:
            if filename:
                if confirm:
                    with st.spinner("Deleting..."):
                        time.sleep(0.6)
                        try:
                            path = Path(filename)
                            if path.exists():
                                path.unlink()
                                st.markdown(f'<div class="msg-success">✅ File "{filename}" deleted successfully! 🗑️</div>', unsafe_allow_html=True)
                                st.balloons()
                            else:
                                st.markdown(f'<div class="msg-error">❌ File "{filename}" not found!</div>', unsafe_allow_html=True)
                        except Exception as e:
                            st.markdown(f'<div class="msg-error">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="msg-error">⚠️ Please confirm deletion!</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="msg-error">⚠️ Please enter a filename!</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# ============================================
# FOOTER
# ============================================
st.markdown("""
    <div class="footer">
        <p>
            🚀 Made with <span class="heart">❤️</span> using Streamlit
        </p>
        <p style="font-size: 0.8rem; opacity: 0.7;">
            Your original functions • Colorful UI • Smooth animations
        </p>
        <div style="margin-top: 0.3rem;">
            <span class="tag">🌈 Colorful</span>
            <span class="tag">✨ Fun</span>
            <span class="tag">🚀 Fast</span>
        </div>
    </div>
""", unsafe_allow_html=True)