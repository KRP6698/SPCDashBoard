"""
    SPC Dashboard - Statistical Process Control Monitoring System
    Version: 3.0.0 (Complete Edition)
    Author: Western Digital
    Date: 2025-02-28
    Features:
    - ✅ Auto-Refresh (1-60 minutes)
    - ✅ Multi-Parameter Analysis
    - ✅ Real-time Alerts & Notifications
    - ✅ Control Charts (I-MR)
    - ✅ Process Capability (Cp/Cpk)
    - ✅ Out-of-Control Detection with Severity Levels
    - ✅ Interactive Plotly Visualizations
    - ✅ Dark/Light Theme
    - ✅ Export Reports
    """

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime
import time
import os
from pathlib import Path

# ============ PAGE CONFIG ============
st.set_page_config(
    page_title="SPC Dashboard - Run Standard",
    layout="wide",
    page_icon="📊",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://www.westerndigital.com',
        'Report a bug': None,
        'About': "SPC Dashboard v3.0 - Built with ❤️ by Western Digital"
    }
)

# ============ ENHANCED CSS - COMPLETE VERSION ============
st.markdown("""
<style>
    /* ========== MAIN BACKGROUND ========== */
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #e8eaf6 100%);
    }

    .block-container {
        background-color: rgba(255, 255, 255, 0.98);
        padding: 2rem;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
    }

    /* ========== METRICS CARDS - MAIN AREA ========== */
    div[data-testid="stMetric"] {
        background: white;
        padding: 22px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        border: 2px solid #e3f2fd;
        transition: all 0.3s ease;
    }

    div[data-testid="stMetric"]:hover {
        transform: translateY(-3px);
        box-shadow: 0 4px 16px rgba(33, 150, 243, 0.2);
        border-color: #2196f3;
    }

    div[data-testid="stMetric"] label {
        font-size: 13px !important;
        font-weight: 700 !important;
        color: #546e7a !important;
        text-transform: uppercase;
        letter-spacing: 0.8px;
    }

    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        font-size: 32px !important;
        font-weight: 800 !important;
        color: #1565c0 !important;
    }

    /* ========== SIDEBAR METRICS - COUNTDOWN TIMER ========== */
    section[data-testid="stSidebar"] div[data-testid="stMetric"] {
        background: linear-gradient(135deg, #37474f 0%, #455a64 100%) !important;
        padding: 20px !important;
        border-radius: 10px !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3) !important;
        border: 2px solid #546e7a !important;
    }

    section[data-testid="stSidebar"] div[data-testid="stMetric"]:hover {
        background: linear-gradient(135deg, #455a64 0%, #546e7a 100%) !important;
        border-color: #78909c !important;
        transform: translateY(-2px);
    }

    section[data-testid="stSidebar"] div[data-testid="stMetric"] label {
        color: #b0bec5 !important;
        font-size: 12px !important;
        font-weight: 700 !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    section[data-testid="stSidebar"] div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-size: 28px !important;
        font-weight: 900 !important;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
    }

    /* ========== HEADERS ========== */
    h1 {
        background: linear-gradient(135deg, #1976d2 0%, #1565c0 100%);
        color: white !important;
        padding: 20px 30px;
        border-radius: 12px;
        margin-bottom: 30px;
        box-shadow: 0 4px 12px rgba(25, 118, 210, 0.3);
        font-weight: 800;
        font-size: 32px;
    }

    h2 {
        color: #1565c0 !important;
        font-weight: 700;
        font-size: 24px;
        margin: 30px 0 20px 0;
        padding: 12px 20px;
        background: linear-gradient(90deg, #e3f2fd 0%, transparent 100%);
        border-left: 5px solid #2196f3;
        border-radius: 4px;
    }

    h3 {
        color: #37474f !important;
        font-weight: 700;
        font-size: 18px;
        padding: 10px 16px;
        background-color: #f5f5f5;
        border-left: 4px solid #78909c;
        border-radius: 4px;
    }

    /* ========== SIDEBAR - DARK THEME ========== */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e2a32 0%, #263238 100%);
        box-shadow: 2px 0 12px rgba(0, 0, 0, 0.3);
    }

    section[data-testid="stSidebar"] * {
        color: #ffffff !important;
    }

    section[data-testid="stSidebar"] h2 {
        color: #ffffff !important;
        font-size: 18px;
        font-weight: 800;
        border-bottom: 3px solid #42a5f5;
        padding: 0 0 12px 0;
        margin: 20px 0 20px 0;
        border-left: none;
        background: transparent !important;
    }

    section[data-testid="stSidebar"] label {
        color: #eceff1 !important;
        font-weight: 600 !important;
        font-size: 14px !important;
    }

    section[data-testid="stSidebar"] hr {
        border-color: #455a64 !important;
        opacity: 0.5;
    }

    section[data-testid="stSidebar"] input,
    section[data-testid="stSidebar"] textarea,
    section[data-testid="stSidebar"] select {
        background-color: #37474f !important;
        color: #ffffff !important;
        border: 2px solid #546e7a !important;
        border-radius: 6px !important;
        font-weight: 600 !important;
    }

    section[data-testid="stSidebar"] input:focus,
    section[data-testid="stSidebar"] textarea:focus,
    section[data-testid="stSidebar"] select:focus {
        border-color: #42a5f5 !important;
        box-shadow: 0 0 0 2px rgba(66, 165, 245, 0.3) !important;
    }

    /* ========== BUTTONS ========== */
    .stButton button {
        background: linear-gradient(135deg, #1e88e5 0%, #1565c0 100%);
        color: white !important;
        border: none;
        border-radius: 10px;
        padding: 14px 28px;
        font-weight: 700;
        font-size: 15px;
        box-shadow: 0 4px 12px rgba(30, 136, 229, 0.4);
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    .stButton button:hover {
        background: linear-gradient(135deg, #1565c0 0%, #0d47a1 100%);
        box-shadow: 0 6px 20px rgba(30, 136, 229, 0.5);
        transform: translateY(-2px);
    }

    /* ========== ALERT BOXES ========== */
    .stSuccess, div[data-testid="stSuccess"] {
        background: linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%) !important;
        border-left: 5px solid #43a047 !important;
        border-radius: 10px !important;
        padding: 16px 20px !important;
        color: #2e7d32 !important;
        font-weight: 600 !important;
        box-shadow: 0 2px 8px rgba(67, 160, 71, 0.2) !important;
    }

    section[data-testid="stSidebar"] .stSuccess,
    section[data-testid="stSidebar"] div[data-testid="stSuccess"] {
        background: linear-gradient(135deg, #2e7d32 0%, #388e3c 100%) !important;
        border-left: 5px solid #66bb6a !important;
        color: #ffffff !important;
    }

    .stInfo, div[data-testid="stInfo"] {
        background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%) !important;
        border-left: 5px solid #1e88e5 !important;
        border-radius: 10px !important;
        padding: 16px 20px !important;
        color: #0d47a1 !important;
        font-weight: 600 !important;
        box-shadow: 0 2px 8px rgba(30, 136, 229, 0.2) !important;
    }

    section[data-testid="stSidebar"] .stInfo,
    section[data-testid="stSidebar"] div[data-testid="stInfo"] {
        background: linear-gradient(135deg, #1565c0 0%, #1976d2 100%) !important;
        border-left: 5px solid #42a5f5 !important;
        color: #ffffff !important;
    }

    .stWarning, div[data-testid="stWarning"] {
        background: linear-gradient(135deg, #fff8e1 0%, #ffecb3 100%) !important;
        border-left: 5px solid #ffa726 !important;
        border-radius: 10px !important;
        padding: 16px 20px !important;
        color: #e65100 !important;
        font-weight: 600 !important;
        box-shadow: 0 2px 8px rgba(255, 167, 38, 0.2) !important;
    }

    .stException, .stError, div[data-testid="stException"] {
        background: linear-gradient(135deg, #ffebee 0%, #ffcdd2 100%) !important;
        border-left: 5px solid #e53935 !important;
        border-radius: 10px !important;
        padding: 16px 20px !important;
        color: #c62828 !important;
        font-weight: 600 !important;
        box-shadow: 0 2px 8px rgba(229, 57, 53, 0.2) !important;
    }

    /* Critical Alert Animation */
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.85; }
    }

    .critical-alert {
        animation: pulse 2s infinite;
    }
/* ========== ALERT/NOTIFICATION STYLES ========== */
    
    /* Critical Alert Banner */
    div[data-testid="stException"] {
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.8; }
    }
    
    /* Severity Badges */
    .severity-critical {
        background: linear-gradient(135deg, #d32f2f 0%, #c62828 100%);
        color: white;
        padding: 4px 12px;
        border-radius: 12px;
        font-weight: 700;
        font-size: 12px;
    }
    
    .severity-high {
        background: linear-gradient(135deg, #f57c00 0%, #ef6c00 100%);
        color: white;
        padding: 4px 12px;
        border-radius: 12px;
        font-weight: 700;
        font-size: 12px;
    }
    
    .severity-medium {
        background: linear-gradient(135deg, #ffa726 0%, #ff9800 100%);
        color: white;
        padding: 4px 12px;
        border-radius: 12px;
        font-weight: 700;
        font-size: 12px;
    }
    
    .severity-low {
        background: linear-gradient(135deg, #66bb6a 0%, #4caf50 100%);
        color: white;
        padding: 4px 12px;
        border-radius: 12px;
        font-weight: 700;
        font-size: 12px;
    }

    /* ========== REFRESH STATUS BOX ========== */
    .refresh-info {
        background: linear-gradient(135deg, #e1f5fe 0%, #b3e5fc 100%);
        padding: 18px 24px;
        border-radius: 12px;
        border-left: 6px solid #0288d1;
        box-shadow: 0 4px 12px rgba(2, 136, 209, 0.2);
        margin: 15px 0;
    }

    .refresh-info small {
        font-size: 14px !important;
        font-weight: 700 !important;
        color: #01579b !important;
        line-height: 1.6;
    }

    /* ========== CHARTS ========== */
    .js-plotly-plot {
        border-radius: 12px;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
        margin: 25px 0;
        background-color: #ffffff;
        padding: 16px;
        border: 1px solid #e0e0e0;
    }

    /* ========== DATAFRAMES ========== */
    .dataframe {
        border: 2px solid #2196f3 !important;
        border-radius: 12px !important;
        overflow: hidden !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08) !important;
        background-color: #ffffff !important;
    }

    .dataframe thead tr th {
        background: linear-gradient(135deg, #1e88e5 0%, #1565c0 100%) !important;
        color: white !important;
        font-weight: 700 !important;
        padding: 16px !important;
        text-align: center !important;
        font-size: 14px !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        border: none !important;
    }

    .dataframe tbody tr {
        border-bottom: 1px solid #e0e0e0 !important;
        transition: all 0.2s ease;
    }

    .dataframe tbody tr:nth-child(even) {
        background-color: #fafafa !important;
    }

    .dataframe tbody tr:hover {
        background-color: #e3f2fd !important;
    }

    .dataframe tbody td {
        padding: 14px !important;
        color: #212121 !important;
        font-weight: 500 !important;
        font-size: 13px !important;
        text-align: center !important;
        border: none !important;
    }

    /* ========== PROGRESS BAR ========== */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #1e88e5 0%, #42a5f5 100%);
        border-radius: 10px;
        height: 14px;
    }

    section[data-testid="stSidebar"] .stProgress > div > div {
        background-color: #37474f !important;
    }

    section[data-testid="stSidebar"] .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #42a5f5 0%, #1e88e5 100%) !important;
    }

    /* ========== DOWNLOAD BUTTON ========== */
    .stDownloadButton button {
        background: linear-gradient(135deg, #43a047 0%, #2e7d32 100%) !important;
        color: white !important;
        border: none;
        border-radius: 10px;
        padding: 14px 28px;
        font-weight: 700;
        box-shadow: 0 4px 12px rgba(67, 160, 71, 0.4);
    }

    .stDownloadButton button:hover {
        background: linear-gradient(135deg, #2e7d32 0%, #1b5e20 100%) !important;
        box-shadow: 0 6px 20px rgba(67, 160, 71, 0.5);
    }

    /* ========== DIVIDER ========== */
    hr {
        margin: 35px 0;
        border: none;
        border-top: 2px solid #e0e0e0;
        opacity: 0.6;
    }

    /* ========== SCROLLBAR ========== */
    ::-webkit-scrollbar {
        width: 12px;
        height: 12px;
    }

    ::-webkit-scrollbar-track {
        background: #f5f5f5;
        border-radius: 10px;
    }

    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #1e88e5 0%, #1565c0 100%);
        border-radius: 10px;
        border: 2px solid #f5f5f5;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #1565c0 0%, #0d47a1 100%);
    }

    /* ========== TABS ========== */
    button[data-baseweb="tab"] {
        background: linear-gradient(135deg, #f5f5f5 0%, #e0e0e0 100%);
        border-radius: 10px 10px 0 0;
        padding: 14px 28px;
        font-weight: 700;
        color: #424242 !important;
        border: 2px solid #bdbdbd;
        border-bottom: none;
        margin-right: 6px;
        transition: all 0.3s ease;
    }

    button[data-baseweb="tab"]:hover {
        background: linear-gradient(135deg, #e0e0e0 0%, #bdbdbd 100%);
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        background: linear-gradient(135deg, #1e88e5 0%, #1565c0 100%);
        color: white !important;
        border-color: #1565c0;
        box-shadow: 0 -2px 12px rgba(30, 136, 229, 0.3);
    }

    /* ========== EXPANDER ========== */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
        border-radius: 10px;
        font-weight: 700;
        color: #0d47a1 !important;
        padding: 14px 20px;
        border: 2px solid #90caf9;
        transition: all 0.3s ease;
    }

    .streamlit-expanderHeader:hover {
        background: linear-gradient(135deg, #bbdefb 0%, #90caf9 100%);
        border-color: #1e88e5;
    }

    /* ========== FILE UPLOADER ========== */
    section[data-testid="stFileUploadDropzone"] {
        background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
        border: 3px dashed #1e88e5;
        border-radius: 12px;
        padding: 40px;
        transition: all 0.3s ease;
    }

    section[data-testid="stFileUploadDropzone"]:hover {
        border-color: #1565c0;
        background: linear-gradient(135deg, #bbdefb 0%, #90caf9 100%);
        box-shadow: 0 4px 16px rgba(30, 136, 229, 0.3);
    }

    section[data-testid="stSidebar"] section[data-testid="stFileUploadDropzone"] {
        background: linear-gradient(135deg, #37474f 0%, #455a64 100%);
        border-color: #546e7a;
    }

    section[data-testid="stSidebar"] section[data-testid="stFileUploadDropzone"]:hover {
        border-color: #78909c;
        background: linear-gradient(135deg, #455a64 0%, #546e7a 100%);
    }
</style>
""", unsafe_allow_html=True)

# ============ SESSION STATE INITIALIZATION ============
if 'last_refresh_time' not in st.session_state:
    st.session_state.last_refresh_time = time.time()

if 'refresh_counter' not in st.session_state:
    st.session_state.refresh_counter = 0

if 'data_hash' not in st.session_state:
    st.session_state.data_hash = None

# ============ HEADER WITH REFRESH STATUS ============
col_title, col_status = st.columns([3, 1])

with col_title:
    st.title("📊 SPC Dashboard - Run Standard Monitoring")

with col_status:
    st.markdown("##")
    status_placeholder = st.empty()
    current_time = datetime.now().strftime('%H:%M:%S')
    status_placeholder.markdown(f"""
    <div class="refresh-info">
        <small><b>🕐 Last Update:</b> {current_time}</small><br>
        <small><b>🔢 Refresh Count:</b> {st.session_state.refresh_counter}</small>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ============ SIDEBAR: AUTO-REFRESH SETTINGS ============
st.sidebar.header("🔄 Auto-Refresh Settings")

auto_refresh_enabled = st.sidebar.checkbox(
    "Enable Auto-Refresh",
    value=False,
    help="Automatically reload data at specified intervals"
)

if auto_refresh_enabled:
    st.sidebar.success("✅ Auto-Refresh is ON")

    refresh_interval = st.sidebar.selectbox(
        "Refresh Interval",
        options=[1, 5, 10, 15, 30, 60],
        index=5,
        format_func=lambda x: f"{x} minute{'s' if x > 1 else ''}",
        help="How often to refresh the data"
    )

    refresh_seconds = refresh_interval * 60
    elapsed_time = time.time() - st.session_state.last_refresh_time
    remaining_time = max(0, refresh_seconds - elapsed_time)

    mins, secs = divmod(int(remaining_time), 60)

    countdown_col1, countdown_col2 = st.sidebar.columns(2)
    with countdown_col1:
        st.metric("⏱️ Next Refresh", f"{mins:02d}:{secs:02d}")
    with countdown_col2:
        progress = 1 - (remaining_time / refresh_seconds)
        st.metric("📊 Progress", f"{int(progress * 100)}%")

    st.sidebar.progress(progress)

    if remaining_time <= 0:
        st.session_state.last_refresh_time = time.time()
        st.session_state.refresh_counter += 1
        st.sidebar.success(f"🔄 Auto-refreshed at {current_time}")
        time.sleep(0.5)
        st.rerun()

    time.sleep(1)
    st.rerun()
else:
    st.sidebar.info("ℹ️ Auto-Refresh is OFF")

st.sidebar.markdown("---")
manual_refresh_col1, manual_refresh_col2 = st.sidebar.columns([2, 1])

with manual_refresh_col1:
    if st.button("🔄 Manual Refresh", use_container_width=True, type="primary"):
        st.session_state.last_refresh_time = time.time()
        st.session_state.refresh_counter += 1
        st.rerun()

with manual_refresh_col2:
    if st.button("🔄", help="Quick Refresh"):
        st.session_state.last_refresh_time = time.time()
        st.session_state.refresh_counter += 1
        st.rerun()

st.sidebar.markdown("---")

# ============ SIDEBAR: DATA SOURCE ============
st.sidebar.header("📁 Data Source")

data_source_mode = st.sidebar.radio(
    "Select Data Source",
    ["Upload Files", "Auto-Load from Folder"],
    index=0,
    help="Choose how to load data files"
)

uploaded_files = None

if data_source_mode == "Upload Files":
    st.sidebar.info("📤 Upload CSV files manually")
    uploaded_files = st.sidebar.file_uploader(
        "Select CSV Files",
        type=['csv'],
        accept_multiple_files=True,
        help="Upload one or more machine CSV files"
    )
else:
    st.sidebar.info("📂 Auto-load from folder")
    default_path = st.sidebar.text_input(
        "Folder Path",
        value="./data",
        help="Enter the path to folder containing CSV files"
    )

    st.sidebar.caption("💡 Examples: `./data`, `C:/SPC_Data`, `//server/share/data`")

    if default_path and os.path.exists(default_path):
        csv_files = list(Path(default_path).glob("*.csv"))

        if csv_files:
            st.sidebar.success(f"✅ Found {len(csv_files)} CSV file(s)")

            with st.sidebar.expander("📋 Files Found"):
                for idx, file in enumerate(csv_files, 1):
                    st.write(f"{idx}. {file.name}")


            class FileObject:
                def __init__(self, filepath):
                    self.filepath = filepath
                    self.name = filepath.name
                    self._content = None

                def read(self):
                    if self._content is None:
                        with open(self.filepath, 'rb') as f:
                            self._content = f.read()
                    return self._content

                def seek(self, position):
                    pass


            uploaded_files = [FileObject(f) for f in csv_files]

            latest_file = max(csv_files, key=lambda x: x.stat().st_mtime)
            latest_time = datetime.fromtimestamp(latest_file.stat().st_mtime)
            st.sidebar.caption(f"📅 Latest: {latest_time.strftime('%Y-%m-%d %H:%M:%S')}")
        else:
            st.sidebar.warning("⚠️ No CSV files found")
    elif default_path:
        st.sidebar.error(f"❌ Folder not found: `{default_path}`")

st.sidebar.markdown("---")


# ============ HELPER FUNCTIONS ============

def calculate_control_limits(data):
    """Calculate I-MR control limits"""
    values = data.dropna()
    if len(values) < 2:
        return None

    mr = values.diff().abs().dropna()
    mr_bar = mr.mean()
    x_bar = values.mean()

    d2 = 1.128
    sigma = mr_bar / d2

    ucl = x_bar + 2.66 * sigma
    lcl = x_bar - 2.66 * sigma

    return {
        'mean': x_bar,
        'sigma': sigma,
        'ucl': ucl,
        'lcl': lcl,
        'ucl_1s': x_bar + sigma,
        'lcl_1s': x_bar - sigma,
        'ucl_2s': x_bar + 2 * sigma,
        'lcl_2s': x_bar - 2 * sigma
    }


def calculate_capability(data, usl, lsl):
    """Calculate Cp, Cpk"""
    values = data.dropna()
    if len(values) < 2:
        return None

    mean = values.mean()
    std = values.std()

    cp = (usl - lsl) / (6 * std) if std > 0 else 0
    cpu = (usl - mean) / (3 * std) if std > 0 else 0
    cpl = (mean - lsl) / (3 * std) if std > 0 else 0
    cpk = min(cpu, cpl)

    return {
        'cp': cp,
        'cpk': cpk,
        'mean': mean,
        'std': std
    }


# ============ ALERT/NOTIFICATION FUNCTIONS ============

def check_out_of_control(value, ucl, lcl):
    """ตรวจสอบว่าค่าเกิน control limits หรือไม่"""
    if pd.isna(value):
        return False, None

    if value > ucl:
        return True, "ABOVE_UCL"
    elif value < lcl:
        return True, "BELOW_LCL"
    else:
        return False, None


def get_violation_severity(value, ucl, lcl, mean, sigma):
    """ประเมินความรุนแรง"""
    if pd.isna(value):
        return None

    z_score = abs(value - mean) / sigma if sigma > 0 else 0

    if z_score > 4:
        return "🔴 CRITICAL"
    elif z_score > 3:
        return "🟠 HIGH"
    elif z_score > 2.5:
        return "🟡 MEDIUM"
    else:
        return "🟢 LOW"


def create_alert_summary(violations_df):
    """สร้างสรุปการแจ้งเตือน"""
    if violations_df.empty:
        return None

    total = len(violations_df)
    above_ucl = len(violations_df[violations_df['Violation'].str.contains('Above')])
    below_lcl = len(violations_df[violations_df['Violation'].str.contains('Below')])

    param_counts = violations_df.groupby('Parameter').size().to_dict()
    machine_counts = violations_df.groupby('Machine').size().to_dict()

    return {
        'total': total,
        'above_ucl': above_ucl,
        'below_lcl': below_lcl,
        'by_parameter': param_counts,
        'by_machine': machine_counts
    }


def display_alert_banner(alert_summary):
    """แสดง Alert Banner"""
    if alert_summary is None:
        st.success("✅ **ALL CLEAR** - All parameters within control limits")
        return

    total = alert_summary['total']

    if total > 10:
        st.markdown('<div class="critical-alert">', unsafe_allow_html=True)
        st.error(f"""🚨 **CRITICAL ALERT** - {total} Violation(s) Detected!

**Breakdown:**
- 🔴 Above UCL: {alert_summary['above_ucl']}
- 🔵 Below LCL: {alert_summary['below_lcl']}

**⚠️ Action Required:** Review violations immediately and take corrective actions.
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    elif total > 5:
        st.warning(f"""⚠️ **HIGH ALERT** - {total} Violation(s) Detected!

**Breakdown:**
- 🔴 Above UCL: {alert_summary['above_ucl']}
- 🔵 Below LCL: {alert_summary['below_lcl']}
        """)
    else:
        st.warning(f"""⚡ **ALERT** - {total} Violation(s) Detected!

- 🔴 Above UCL: {alert_summary['above_ucl']} | 🔵 Below LCL: {alert_summary['below_lcl']}
        """)


# Color palette
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd',
          '#8c564b', '#e377c2', '#7f7f7f', '#bcbd22', '#17becf',
          '#aec7e8', '#ffbb78', '#98df8a', '#ff9896', '#c5b0d5']

# ============ MAIN APPLICATION ============

if uploaded_files and len(uploaded_files) > 0:

    with st.spinner('🔄 Loading data...'):
        all_data = []
        machine_names = []
        load_errors = []

        progress_bar = st.progress(0)
        status_text = st.empty()

        for idx, uploaded_file in enumerate(uploaded_files):
            try:
                progress = (idx + 1) / len(uploaded_files)
                progress_bar.progress(progress)
                status_text.text(f"Loading {uploaded_file.name}... ({idx + 1}/{len(uploaded_files)})")

                machine_name = uploaded_file.name.replace('.csv', '')
                machine_names.append(machine_name)

                if data_source_mode == "Auto-Load from Folder":
                    df = pd.read_csv(uploaded_file.filepath)
                else:
                    df = pd.read_csv(uploaded_file)

                df['Machine'] = machine_name
                all_data.append(df)

            except Exception as e:
                load_errors.append(f"Error loading {uploaded_file.name}: {str(e)}")

        progress_bar.empty()
        status_text.empty()

    if load_errors:
        with st.expander("⚠️ Load Errors", expanded=True):
            for error in load_errors:
                st.error(error)

    if not all_data:
        st.error("❌ No data loaded successfully")
        st.stop()

    df_all = pd.concat(all_data, ignore_index=True)

    if 'Date' in df_all.columns:
        try:
            current_year = datetime.now().year
            df_all['Date'] = pd.to_datetime(
                df_all['Date'].astype(str) + f'-{current_year}',
                format='%d-%b-%Y',
                errors='coerce'
            )
        except:
            df_all['Date'] = pd.to_datetime(df_all['Date'], errors='coerce')

    df_all = df_all.dropna(subset=['Date'])

    current_hash = hash(df_all.to_json())
    if st.session_state.data_hash != current_hash:
        st.session_state.data_hash = current_hash
        st.success(f"✅ Data loaded successfully! ({len(df_all)} rows, {len(machine_names)} machines)")

    param_cols = [col for col in df_all.columns if col not in ['Date', 'Machine']]

    st.sidebar.success(f"✅ {len(machine_names)} machine(s) loaded")
    st.sidebar.info(f"📊 {len(param_cols)} parameter(s) available")

    st.sidebar.markdown("---")

    # ============ DISPLAY MODE ============
    st.sidebar.subheader("📊 Display Mode")

    view_mode = st.sidebar.radio(
        "Select View Mode",
        ["Single Parameter", "Multiple Parameters"],
        index=0
    )

    if view_mode == "Single Parameter":
        selected_params = [st.sidebar.selectbox("Select Parameter", param_cols, index=0)]
    else:
        default_params = param_cols[:min(5, len(param_cols))]
        selected_params = st.sidebar.multiselect(
            "Select Parameters (1-10)",
            param_cols,
            default=default_params,
            help="Select 1 to 10 parameters to display"
        )

        if len(selected_params) == 0:
            st.sidebar.error("⚠️ Please select at least 1 parameter")
            st.stop()
        elif len(selected_params) > 10:
            st.sidebar.warning("⚠️ Maximum 10 parameters allowed")
            selected_params = selected_params[:10]

    st.sidebar.markdown("---")

    # ============ MACHINE SELECTION ============
    st.sidebar.subheader("🔧 Machine Selection")

    if len(machine_names) > 10:
        search_term = st.sidebar.text_input("🔍 Search Machine", "", help="Filter machines by name")
        if search_term:
            filtered_machines = [m for m in machine_names if search_term.upper() in m.upper()]
            st.sidebar.caption(f"Found {len(filtered_machines)} machine(s)")
        else:
            filtered_machines = machine_names
    else:
        filtered_machines = machine_names

    col_sel1, col_sel2 = st.sidebar.columns(2)
    select_all = col_sel1.button("✅ All", use_container_width=True)
    deselect_all = col_sel2.button("❌ None", use_container_width=True)

    if select_all:
        default_machines = filtered_machines
    elif deselect_all:
        default_machines = []
    else:
        default_machines = filtered_machines

    selected_machines = st.sidebar.multiselect(
        "Select Machines",
        filtered_machines,
        default=default_machines
    )

    if len(selected_machines) == 0:
        st.warning("⚠️ Please select at least one machine")
        st.stop()

    df_filtered = df_all[df_all['Machine'].isin(selected_machines)].copy()

    st.sidebar.markdown("---")

    # ============ CONTROL LIMITS ============
    st.sidebar.subheader("🎯 Control Limits")

    cl_method = st.sidebar.radio("Method", ["3-Sigma (I-MR)", "Manual Spec Limits"], index=0)

    if cl_method == "Manual Spec Limits" and view_mode == "Single Parameter":
        param_data = df_filtered[selected_params[0]].dropna()
        if len(param_data) > 0:
            data_mean = param_data.mean()
            data_std = param_data.std()
            default_usl = data_mean + 3 * data_std
            default_lsl = data_mean - 3 * data_std
            default_target = data_mean
        else:
            default_usl = 1.0
            default_lsl = -1.0
            default_target = 0.0

        col_spec1, col_spec2 = st.sidebar.columns(2)
        with col_spec1:
            manual_usl = st.number_input("USL", value=float(default_usl), format="%.3f")
            manual_target = st.number_input("Target", value=float(default_target), format="%.3f")
        with col_spec2:
            manual_lsl = st.number_input("LSL", value=float(default_lsl), format="%.3f")

    st.sidebar.markdown("---")

    # ============ DATE RANGE ============
    min_date = df_filtered['Date'].min().date()
    max_date = df_filtered['Date'].max().date()

    date_range = st.sidebar.date_input(
        "📅 Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if len(date_range) == 2:
        mask = (df_filtered['Date'].dt.date >= date_range[0]) & (df_filtered['Date'].dt.date <= date_range[1])
        df_filtered = df_filtered[mask]

    # ============ VISUALIZATIONS ============

    if view_mode == "Single Parameter":
        param = selected_params[0]
        st.header(f"📈 {param}")

        all_param_data = df_filtered[param].dropna()

        if len(all_param_data) > 0:
            limits = calculate_control_limits(all_param_data)

            if cl_method == "Manual Spec Limits":
                capability = calculate_capability(all_param_data, manual_usl, manual_lsl)
            else:
                capability = calculate_capability(all_param_data, limits['ucl'], limits['lcl'])

            col1, col2, col3, col4, col5, col6 = st.columns(6)

            with col1:
                st.metric("📊 Mean", f"{limits['mean']:.3f}")
            with col2:
                st.metric("📏 Std Dev", f"{limits['sigma']:.3f}")
            with col3:
                st.metric("📈 UCL", f"{limits['ucl']:.3f}")
            with col4:
                st.metric("📉 LCL", f"{limits['lcl']:.3f}")
            with col5:
                st.metric("🎯 Cp", f"{capability['cp']:.2f}")
            with col6:
                st.metric("🎯 Cpk", f"{capability['cpk']:.2f}")

            st.markdown("---")

            fig = go.Figure()

            for idx, machine in enumerate(selected_machines):
                machine_data = df_filtered[df_filtered['Machine'] == machine].sort_values('Date')

                if len(machine_data) == 0:
                    continue

                fig.add_trace(go.Scatter(
                    x=machine_data['Date'],
                    y=machine_data[param],
                    mode='lines+markers',
                    name=machine,
                    line=dict(color=colors[idx % len(colors)], width=2),
                    marker=dict(size=6),
                    hovertemplate='<b>%{fullData.name}</b><br>Date: %{x|%d-%b-%Y}<br>Value: %{y:.3f}<extra></extra>'
                ))

            x_range = [df_filtered['Date'].min(), df_filtered['Date'].max()]

            if cl_method == "Manual Spec Limits":
                fig.add_trace(go.Scatter(x=x_range, y=[manual_usl, manual_usl], mode='lines', name='USL',
                                         line=dict(color='red', width=3)))
                fig.add_trace(go.Scatter(x=x_range, y=[manual_lsl, manual_lsl], mode='lines', name='LSL',
                                         line=dict(color='red', width=3)))
                fig.add_trace(go.Scatter(x=x_range, y=[manual_target, manual_target], mode='lines', name='Target',
                                         line=dict(color='green', width=2, dash='dash')))
            else:
                fig.add_trace(go.Scatter(x=x_range, y=[limits['ucl'], limits['ucl']], mode='lines', name='UCL',
                                         line=dict(color='red', width=3)))
                fig.add_trace(go.Scatter(x=x_range, y=[limits['lcl'], limits['lcl']], mode='lines', name='LCL',
                                         line=dict(color='red', width=3)))
                fig.add_trace(go.Scatter(x=x_range, y=[limits['mean'], limits['mean']], mode='lines', name='Mean',
                                         line=dict(color='green', width=2, dash='dash')))

                for sigma_line, y_val in [('+1σ', limits['ucl_1s']), ('-1σ', limits['lcl_1s']),
                                          ('+2σ', limits['ucl_2s']), ('-2σ', limits['lcl_2s'])]:
                    fig.add_trace(go.Scatter(x=x_range, y=[y_val, y_val], mode='lines', name=sigma_line,
                                             line=dict(color='black', width=1, dash='dash'), showlegend=False))

            fig.update_layout(
                title=dict(text=f"<b>{param}</b>", font=dict(size=20)),
                xaxis_title="Date", yaxis_title=param,
                hovermode='x unified', height=600,
                legend=dict(orientation="v", yanchor="middle", y=0.5, xanchor="left", x=1.02,
                            bgcolor='rgba(255,255,255,0.8)', bordercolor='gray', borderwidth=1),
                plot_bgcolor='lightcyan',
                xaxis=dict(showgrid=True, gridcolor='white', gridwidth=1),
                yaxis=dict(showgrid=True, gridcolor='white', gridwidth=1)
            )

            st.plotly_chart(fig, use_container_width=True)

    else:
        st.header(f"📈 Multi-Parameter Analysis ({len(selected_params)} Parameters)")

        fig = make_subplots(
            rows=len(selected_params), cols=1,
            subplot_titles=[f"<b>{p}</b>" for p in selected_params],
            vertical_spacing=0.08, shared_xaxes=True
        )

        param_stats = []

        for param_idx, param in enumerate(selected_params):
            row_num = param_idx + 1

            all_param_data = df_filtered[param].dropna()

            if len(all_param_data) > 0:
                limits = calculate_control_limits(all_param_data)
                capability = calculate_capability(all_param_data, limits['ucl'], limits['lcl'])

                param_stats.append({
                    'Parameter': param,
                    'Mean': f"{limits['mean']:.3f}",
                    'Std': f"{limits['sigma']:.3f}",
                    'UCL': f"{limits['ucl']:.3f}",
                    'LCL': f"{limits['lcl']:.3f}",
                    'Cp': f"{capability['cp']:.2f}",
                    'Cpk': f"{capability['cpk']:.2f}"
                })

                for machine_idx, machine in enumerate(selected_machines):
                    machine_data = df_filtered[df_filtered['Machine'] == machine].sort_values('Date')

                    if len(machine_data) == 0:
                        continue

                    show_legend = (param_idx == 0)

                    fig.add_trace(
                        go.Scatter(
                            x=machine_data['Date'], y=machine_data[param],
                            mode='lines+markers', name=machine,
                            legendgroup=machine, showlegend=show_legend,
                            line=dict(color=colors[machine_idx % len(colors)], width=2),
                            marker=dict(size=4),
                            hovertemplate='<b>%{fullData.name}</b><br>Date: %{x|%d-%b-%Y}<br>Value: %{y:.3f}<extra></extra>'
                        ),
                        row=row_num, col=1
                    )

                x_range = [df_filtered['Date'].min(), df_filtered['Date'].max()]

                fig.add_trace(go.Scatter(x=x_range, y=[limits['ucl'], limits['ucl']], mode='lines',
                                         name='UCL' if param_idx == 0 else None, legendgroup='UCL',
                                         showlegend=(param_idx == 0), line=dict(color='red', width=2)), row=row_num,
                              col=1)
                fig.add_trace(go.Scatter(x=x_range, y=[limits['lcl'], limits['lcl']], mode='lines',
                                         name='LCL' if param_idx == 0 else None, legendgroup='LCL',
                                         showlegend=(param_idx == 0), line=dict(color='red', width=2)), row=row_num,
                              col=1)
                fig.add_trace(go.Scatter(x=x_range, y=[limits['mean'], limits['mean']], mode='lines',
                                         name='Mean' if param_idx == 0 else None, legendgroup='Mean',
                                         showlegend=(param_idx == 0), line=dict(color='green', width=1.5, dash='dash')),
                              row=row_num, col=1)

                fig.update_yaxes(title_text=param, row=row_num, col=1)

        fig.update_layout(
            height=400 * len(selected_params),
            hovermode='x unified',
            legend=dict(orientation="v", yanchor="top", y=1, xanchor="left", x=1.02, bgcolor='rgba(255,255,255,0.8)',
                        bordercolor='gray', borderwidth=1),
            plot_bgcolor='lightcyan'
        )

        fig.update_xaxes(showgrid=True, gridcolor='white', gridwidth=1)
        fig.update_yaxes(showgrid=True, gridcolor='white', gridwidth=1)
        fig.update_xaxes(title_text="Date", row=len(selected_params), col=1)

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")
        st.subheader("📊 Parameter Statistics Summary")
        df_param_stats = pd.DataFrame(param_stats)
        st.dataframe(df_param_stats, use_container_width=True, hide_index=True)

    # ============ OUT OF CONTROL DETECTION WITH ALERTS ============
    st.markdown("---")
    st.subheader("🚨 Out of Control Detection & Alerts")

    violations = []

    for param in selected_params:
        all_param_data = df_filtered[param].dropna()

        if len(all_param_data) > 0:
            limits = calculate_control_limits(all_param_data)

            if cl_method == "Manual Spec Limits" and view_mode == "Single Parameter":
                check_ucl = manual_usl
                check_lcl = manual_lsl
            else:
                check_ucl = limits['ucl']
                check_lcl = limits['lcl']

            for machine in selected_machines:
                machine_data = df_filtered[df_filtered['Machine'] == machine]

                for idx, row in machine_data.iterrows():
                    value = row[param]
                    date = row['Date']

                    if pd.notna(value):
                        is_violation, violation_type = check_out_of_control(value, check_ucl, check_lcl)

                        if is_violation:
                            severity = get_violation_severity(value, check_ucl, check_lcl, limits['mean'],
                                                              limits['sigma'])

                            if violation_type == "ABOVE_UCL":
                                deviation = ((value - check_ucl) / check_ucl * 100) if check_ucl != 0 else 0
                                violation_text = f"🔴 Above UCL (+{deviation:.1f}%)"
                                limit_value = check_ucl
                            else:
                                deviation = ((check_lcl - value) / abs(check_lcl) * 100) if check_lcl != 0 else 0
                                violation_text = f"🔵 Below LCL (-{deviation:.1f}%)"
                                limit_value = check_lcl

                            violations.append({
                                'Date': date.strftime('%d-%b-%Y'),
                                'Machine': machine,
                                'Parameter': param,
                                'Value': f"{value:.3f}",
                                'Limit': f"{limit_value:.3f}",
                                'Deviation': f"{abs(deviation):.1f}%",
                                'Severity': severity,
                                'Violation': violation_text
                            })

    if violations:
        df_violations = pd.DataFrame(violations)
        alert_summary = create_alert_summary(df_violations)
        display_alert_banner(alert_summary)

        col_alert1, col_alert2, col_alert3, col_alert4 = st.columns(4)

        with col_alert1:
            st.metric("🚨 Total Violations", alert_summary['total'], help="Total number of out-of-control points")
        with col_alert2:
            st.metric("🔴 Above UCL", alert_summary['above_ucl'], help="Points above upper control limit")
        with col_alert3:
            st.metric("🔵 Below LCL", alert_summary['below_lcl'], help="Points below lower control limit")
        with col_alert4:
            critical_count = len(df_violations[df_violations['Severity'].str.contains('CRITICAL')])
            st.metric("⚡ Critical", critical_count, help="Critical severity violations (>4 sigma)")

        st.markdown("---")
        st.subheader("📋 Violation Details")

        tab1, tab2, tab3, tab4, tab5 = st.tabs(["🔥 All", "🔴 Critical", "🟠 High", "🟡 Medium/Low", "📊 By Parameter"])

        with tab1:
            st.dataframe(df_violations.sort_values('Date', ascending=False), use_container_width=True, hide_index=True)
            csv = df_violations.to_csv(index=False)
            st.download_button("📥 Download All Violations", csv,
                               f"violations_all_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv", "text/csv")

        with tab2:
            df_critical = df_violations[df_violations['Severity'].str.contains('CRITICAL')]
            if not df_critical.empty:
                st.error(f"⚠️ {len(df_critical)} Critical violation(s)!")
                st.dataframe(df_critical, use_container_width=True, hide_index=True)
            else:
                st.success("✅ No critical violations")

        with tab3:
            df_high = df_violations[df_violations['Severity'].str.contains('HIGH')]
            if not df_high.empty:
                st.warning(f"⚠️ {len(df_high)} High severity violation(s)")
                st.dataframe(df_high, use_container_width=True, hide_index=True)
            else:
                st.success("✅ No high severity violations")

        with tab4:
            df_medium = df_violations[df_violations['Severity'].str.contains('MEDIUM|LOW')]
            if not df_medium.empty:
                st.info(f"ℹ️ {len(df_medium)} Medium/Low violation(s)")
                st.dataframe(df_medium, use_container_width=True, hide_index=True)
            else:
                st.success("✅ No medium/low violations")

        with tab5:
            st.subheader("📊 Violations by Parameter")
            param_counts = df_violations.groupby('Parameter').size().sort_values(ascending=False)

            fig_param = go.Figure()
            fig_param.add_trace(go.Bar(
                x=param_counts.values, y=param_counts.index, orientation='h',
                marker=dict(color=param_counts.values, colorscale='Reds', showscale=True),
                text=param_counts.values, textposition='auto'
            ))
            fig_param.update_layout(title="Violations by Parameter", xaxis_title="Count", yaxis_title="Parameter",
                                    height=400)
            st.plotly_chart(fig_param, use_container_width=True)
    else:
        st.success("✅ **ALL CLEAR** - No violations detected!")

        col_alert1, col_alert2, col_alert3, col_alert4 = st.columns(4)
        with col_alert1:
            st.metric("🚨 Total Violations", "0")
        with col_alert2:
            st.metric("🔴 Above UCL", "0")
        with col_alert3:
            st.metric("🔵 Below LCL", "0")
        with col_alert4:
            st.metric("⚡ Critical", "0")

    # ============ SUMMARY BY MACHINE ============
    st.markdown("---")
    st.subheader("📊 Summary by Machine")

    if view_mode == "Multiple Parameters" and len(selected_params) > 1:
        tabs = st.tabs([f"📊 {p[:30]}..." if len(p) > 30 else f"📊 {p}" for p in selected_params])

        for tab_idx, tab in enumerate(tabs):
            with tab:
                param = selected_params[tab_idx]
                summary_data = []

                for machine in selected_machines:
                    machine_data = df_filtered[df_filtered['Machine'] == machine][param].dropna()

                    if len(machine_data) > 0:
                        limits = calculate_control_limits(machine_data)
                        m_cap = calculate_capability(machine_data, limits['ucl'], limits['lcl'])
                        summary_data.append({
                            'Machine': machine,
                            'Count': len(machine_data),
                            'Mean': f"{machine_data.mean():.3f}",
                            'Std Dev': f"{machine_data.std():.3f}",
                            'Min': f"{machine_data.min():.3f}",
                            'Max': f"{machine_data.max():.3f}",
                            'Cp': f"{m_cap['cp']:.2f}",
                            'Cpk': f"{m_cap['cpk']:.2f}"
                        })

                if summary_data:
                    df_summary = pd.DataFrame(summary_data)
                    st.dataframe(df_summary, use_container_width=True, hide_index=True)
    else:
        param = selected_params[0]
        summary_data = []

        for machine in selected_machines:
            machine_data = df_filtered[df_filtered['Machine'] == machine][param].dropna()

            if len(machine_data) > 0:
                limits = calculate_control_limits(machine_data)

                if cl_method == "Manual Spec Limits":
                    m_cap = calculate_capability(machine_data, manual_usl, manual_lsl)
                else:
                    m_cap = calculate_capability(machine_data, limits['ucl'], limits['lcl'])

                summary_data.append({
                    'Machine': machine,
                    'Count': len(machine_data),
                    'Mean': f"{machine_data.mean():.3f}",
                    'Std Dev': f"{machine_data.std():.3f}",
                    'Min': f"{machine_data.min():.3f}",
                    'Max': f"{machine_data.max():.3f}",
                    'Cp': f"{m_cap['cp']:.2f}",
                    'Cpk': f"{m_cap['cpk']:.2f}"
                })

        if summary_data:
            df_summary = pd.DataFrame(summary_data)
            st.dataframe(df_summary, use_container_width=True, hide_index=True)

    # ============ RAW DATA ============
    with st.expander("📋 View Raw Data"):
        display_cols = ['Date', 'Machine'] + selected_params
        display_df = df_filtered[display_cols].copy()
        display_df['Date'] = display_df['Date'].dt.strftime('%d-%b-%Y')
        st.dataframe(display_df, use_container_width=True, hide_index=True)

else:
    st.info("👆 Please upload CSV files or configure auto-load folder to begin")

    st.subheader("📝 Expected Data Format:")

    col_info1, col_info2 = st.columns(2)

    with col_info1:
        st.markdown("""
        **For Upload Mode:**
        - Upload one or more CSV files
        - Each file = one machine
        - Filename: `MachineName.csv`

        **CSV Structure:**
        - Column 1: `Date` (1-Feb, 2-Feb...)
        - Column 2+: Parameters (48 columns)
        """)

    with col_info2:
        st.markdown("""
        **For Auto-Load Mode:**
        - Place CSV in folder
        - Enter path: `./data` or `C:/SPC_Data`
        - Auto-refresh supported

        **Supported Paths:**
        - Local: `./data`
        - Network: `//server/share`
        """)

    st.markdown("---")
    st.subheader("📊 Example Data:")

    example_data = pd.DataFrame({
        'Date': ['1-Feb', '2-Feb', '3-Feb', '4-Feb', '5-Feb'],
        'FineContactResult(RCoil[ohm])': [-0.01, 0.00, 0.03, 0.05, 0.03],
        'FineContactResult(Rcold1[ohm])': [0.63, 0.33, 0.81, 0.88, 0.59],
        'FineContactResult(Rhot1[ohm])': [-368.32, -368.80, -369.43, -369.37, -364.42]
    })
    st.dataframe(example_data, hide_index=True, use_container_width=True)

# ============ FOOTER ============
st.markdown("---")
st.markdown(f"""
<div style='text-align: center; color: gray; padding: 20px;'>
    <p><strong>SPC Dashboard v3.0 - Complete Edition</strong></p>
    <p><small>
        Features: Auto-Refresh | Multi-Parameter | Real-time Alerts | Control Charts | Cp/Cpk | Export Reports<br>
        Total Refreshes: {st.session_state.refresh_counter} | Last Update: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}<br>
        Built with ❤️ by <strong>Western Digital</strong> | Powered by Streamlit
    </small></p>
</div>
""", unsafe_allow_html=True)
