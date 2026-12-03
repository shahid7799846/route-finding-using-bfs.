
# ==========================================
# UPDATED THEME AND LOCATION DROPDOWN STYLE
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #F7F8FC;
    color: #172033;
}

h1, h2, h3, p, label {
    color: #172033 !important;
}

/* Normal visible location dropdown */
div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1.5px solid #5263B8 !important;
    border-radius: 9px !important;
    min-height: 48px !important;
}

/* Selected location text */
div[data-baseweb="select"] span {
    color: #172033 !important;
    font-weight: 600 !important;
}

/* Dropdown arrow */
div[data-baseweb="select"] svg {
    fill: #303F83 !important;
}

/* Dropdown options */
ul[data-testid="stVirtualDropdown"] {
    background-color: #FFFFFF !important;
}

li[role="option"] {
    background-color: #FFFFFF !important;
    color: #172033 !important;
}

li[role="option"]:hover {
    background-color: #E6EAFE !important;
    color: #172554 !important;
}

/* Find route button */
.stButton > button {
    background: linear-gradient(110deg, #303F83, #6554C0);
    color: #FFFFFF !important;
    border-radius: 10px;
    border: none;
    font-weight: bold;
    min-height: 48px;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E0E5F0;
    border-radius: 12px;
    padding: 15px;
}
</style>
""", unsafe_allow_html=True)
