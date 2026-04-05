import streamlit as st
import pickle
from math import radians, sin, cos, sqrt, atan2
import pandas as pd

# ------------------- PAGE CONFIG -------------------
st.set_page_config(page_title="Food Delivery System", layout="wide")

# ------------------- STYLE -------------------
st.markdown("""
    <style>
    .main {
        background: linear-gradient(to right, #fff7f7, #ffecec);
    }
    h1, h2, h3 {
        color: #d62828;
    }
    .stButton>button {
        background: linear-gradient(to right, #ff416c, #ff4b2b);
        color: white;
        border-radius: 12px;
        height: 3em;
        width: 100%;
        font-size: 16px;
    }
    </style>
""", unsafe_allow_html=True)

# ------------------- LOAD MODEL -------------------
model, le = pickle.load(open("model.pkl", "rb"))

# ------------------- HAVERSINE -------------------
def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a))
    return R * c

# ------------------- TITLE -------------------
st.markdown("## 🍔 Food Delivery Intelligence System")
st.caption("🚚 Smart system to detect delivery issues & improve rider earnings")
st.divider()

# ------------------- INPUT SECTION -------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("📦 Order Details")
    distance = st.slider("📏 Delivery Distance (km)", 1, 10)
    traffic = st.selectbox("🚦 Traffic Condition", ["low", "medium", "high"])
    prep = st.slider("🍳 Food Preparation Time (min)", 5, 40)

with col2:
    st.subheader("📍 Location Details")
    user_lat = st.number_input("📍 Customer Latitude", value=12.9716)
    user_lon = st.number_input("📍 Customer Longitude", value=77.5946)
    rest_lat = st.number_input("🏪 Restaurant Latitude", value=12.9611)
    rest_lon = st.number_input("🏪 Restaurant Longitude", value=77.6387)

# ------------------- PROCESS -------------------
traffic_encoded = le.transform([traffic])[0]
geo_dist = haversine(user_lat, user_lon, rest_lat, rest_lon)

st.info(f"📍 Delivery Distance (Map): {geo_dist:.2f} km")

# ------------------- MAP -------------------
st.markdown("### 🗺️ Live Delivery Map")

map_data = pd.DataFrame({
    "lat": [user_lat, rest_lat],
    "lon": [user_lon, rest_lon]
})

st.map(map_data)

# ------------------- ANALYSIS -------------------
if st.button("🚀 Analyze Delivery"):

    issue = model.predict([[distance, traffic_encoded, prep, geo_dist]])

    # 💰 EARNING LOGIC (RIDER)
    earning = 20 + (distance * 5)

    if traffic == "high":
        earning += 10
    elif traffic == "medium":
        earning += 5

    st.divider()
    st.markdown("### 📊 Delivery Analysis Result")

    # 🚨 ISSUE DETECTION
    if issue[0] == 1:
        st.error("⚠️ High Risk: Delivery Issue Detected (Delay / Wrong Address)")
    else:
        st.success("✅ Delivery is Smooth")

    # 📍 ADDRESS CHECK
    if geo_dist > 1:
        st.warning("📍 Restaurant Location may be incorrect")

    # 💰 EARNING
    st.success(f"💰 Estimated Rider Earning: ₹{earning}")

    # 💡 SMART SUGGESTION
    st.info("💡 Suggestion: Verify address or assign nearest rider")