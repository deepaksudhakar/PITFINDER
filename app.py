
import streamlit as st
from ultralytics import YOLO
from PIL import Image
import ctypes
from pathlib import Path
import pandas as pd

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="PitFinder",
    page_icon="🛣️",
    layout="wide"
)

st.title("🛣️ PitFinder")
st.subheader("AI-Powered Pothole Detection & Road Maintenance")

# --------------------------------
# LOAD C RISK ANALYSIS DLL
# --------------------------------

dll_path = Path(__file__).with_name("risk_analysis.dll")

risk_dll = ctypes.CDLL(str(dll_path))

calculate_risk = risk_dll.calculateRisk

calculate_risk.argtypes = [
    ctypes.c_float,
    ctypes.c_float,
    ctypes.c_float
]

calculate_risk.restype = ctypes.c_int

# --------------------------------
# LOAD YOLO MODEL
# --------------------------------

@st.cache_resource
def load_model():
    return YOLO("best.pt")

model = load_model()

# --------------------------------
# SESSION STATE
# --------------------------------

defaults = {
    "total_potholes": 0,
    "roads_analysed": 0,
    "high_risk_roads": 0,
    "detected_count": 0,
    "detected_image": None,
    "measurements_saved": False,
    "risk_results": [],
    "current_image_name": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# --------------------------------
# WELCOME
# --------------------------------

st.info("Welcome to PitFinder!")

st.divider()

# --------------------------------
# POTHOLE DETECTION
# --------------------------------

st.header("🔍 Pothole Detection")

uploaded_file = st.file_uploader(
    "Upload a road image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(
        image,
        caption="Uploaded Road Image",
        use_container_width=True
    )

    if st.button("Detect Potholes"):

        with st.spinner("AI is analysing the road..."):

            results = model.predict(
                image,
                conf=0.25
            )

            result = results[0]
            count = len(result.boxes)

            st.session_state.detected_count = count
            st.session_state.detected_image = result.plot()

            st.session_state.measurements_saved = False
            st.session_state.risk_results = []

            st.session_state.current_image_name = uploaded_file.name

            st.session_state.total_potholes += count
            st.session_state.roads_analysed += 1

            st.session_state.high_risk_roads = (
                st.session_state.high_risk_roads
            )

    # --------------------------------
    # DISPLAY DETECTION
    # --------------------------------

    if (
        st.session_state.detected_image is not None
        and st.session_state.current_image_name == uploaded_file.name
    ):

        count = st.session_state.detected_count

        st.subheader("Detection Results")

        st.image(
            st.session_state.detected_image,
            caption="AI Detected Potholes",
            use_container_width=True
        )

        st.success(f"{count} potholes detected!")

        # --------------------------------
        # ROAD DETAILS AND MEASUREMENTS
        # --------------------------------

        if count > 0:

            st.divider()

            st.header("🛣️ Road & Pothole Information")

            st.info(
                "Enter road details and measurements for each detected pothole."
            )

            with st.form("pothole_measurements"):

                pothole_data = []

                for i in range(count):

                    st.subheader(f"🕳️ Pothole P{i + 1:03d}")

                    # ROAD INFORMATION

                    st.markdown("**Road Information**")

                    col1, col2 = st.columns(2)

                    with col1:

                        road_id = st.text_input(
                            "Road ID",
                            value=f"R{i + 1:03d}",
                            key=f"road_id_{i}"
                        )

                        road_name = st.text_input(
                            "Road Name",
                            placeholder="Enter road name",
                            key=f"road_name_{i}"
                        )

                    with col2:

                        traffic = st.selectbox(
                            "Traffic Level",
                            ["Low", "Medium", "High"],
                            key=f"traffic_{i}"
                        )

                        importance = st.selectbox(
                            "Road Importance",
                            ["Local Road", "Main Road", "Highway"],
                            key=f"importance_{i}"
                        )

                    st.markdown("**Pothole Measurements**")

                    col1, col2, col3 = st.columns(3)

                    with col1:

                        length = st.number_input(
                            "Length (cm)",
                            min_value=0.1,
                            value=10.0,
                            key=f"length_{i}"
                        )

                    with col2:

                        width = st.number_input(
                            "Width (cm)",
                            min_value=0.1,
                            value=10.0,
                            key=f"width_{i}"
                        )

                    with col3:

                        depth = st.number_input(
                            "Depth (cm)",
                            min_value=0.1,
                            value=5.0,
                            key=f"depth_{i}"
                        )

                    pothole_data.append({
                        "Pothole ID": f"P{i + 1:03d}",
                        "Road ID": road_id,
                        "Road Name": road_name,
                        "Traffic": traffic,
                        "Importance": importance,
                        "Length (cm)": length,
                        "Width (cm)": width,
                        "Depth (cm)": depth
                    })

                    st.divider()

                submitted = st.form_submit_button(
                    "Calculate Risk for All Potholes"
                )

            # --------------------------------
            # C RISK CALCULATION
            # --------------------------------

            if submitted:

                risk_results = []

                for item in pothole_data:

                    risk = calculate_risk(
                        item["Length (cm)"],
                        item["Width (cm)"],
                        item["Depth (cm)"]
                    )

                    if risk == 3:
                        risk_name = "HIGH"

                    elif risk == 2:
                        risk_name = "MEDIUM"

                    else:
                        risk_name = "LOW"

                    item["Area (cm²)"] = round(
                        item["Length (cm)"] * item["Width (cm)"],
                        2
                    )

                    item["Risk Level"] = risk_name

                    risk_results.append(item)

                st.session_state.risk_results = risk_results
                st.session_state.measurements_saved = True

                # Count high-risk roads without duplicates
                high_risk_road_ids = {
                    item["Road ID"]
                    for item in risk_results
                    if item["Risk Level"] == "HIGH"
                }

                st.session_state.high_risk_roads = len(
                    high_risk_road_ids
                )

            # --------------------------------
            # DISPLAY INDIVIDUAL RESULTS
            # --------------------------------

            if st.session_state.measurements_saved:

                st.divider()

                st.header("📊 Individual Risk Analysis")

                for item in st.session_state.risk_results:

                    st.subheader(item["Pothole ID"])

                    st.write(f"**Road ID:** {item['Road ID']}")
                    st.write(f"**Road Name:** {item['Road Name']}")
                    st.write(f"**Traffic Level:** {item['Traffic']}")
                    st.write(f"**Road Importance:** {item['Importance']}")

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Length",
                        f"{item['Length (cm)']} cm"
                    )

                    col2.metric(
                        "Width",
                        f"{item['Width (cm)']} cm"
                    )

                    col3.metric(
                        "Depth",
                        f"{item['Depth (cm)']} cm"
                    )

                    st.write(f"Area: {item['Area (cm²)']} cm²")

                    if item["Risk Level"] == "HIGH":
                        st.error("🔴 HIGH RISK")

                    elif item["Risk Level"] == "MEDIUM":
                        st.warning("🟠 MEDIUM RISK")

                    else:
                        st.success("🟢 LOW RISK")

                    st.divider()

                # --------------------------------
                # COMPLETE RECORD TABLE
                # --------------------------------

                st.header("📋 Complete Pothole Records")

                df = pd.DataFrame(
                    st.session_state.risk_results
                )

                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True
                )

                # DOWNLOAD RECORDS

                csv = df.to_csv(index=False).encode("utf-8")

                st.download_button(
                    "⬇️ Download Pothole Records",
                    data=csv,
                    file_name="pitfinder_records.csv",
                    mime="text/csv"
                )

        else:

            st.warning("No potholes detected in this image.")

# --------------------------------
# DASHBOARD
# --------------------------------

st.divider()

st.header("📊 PitFinder Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Potholes",
    st.session_state.total_potholes
)

col2.metric(
    "High Risk Roads",
    st.session_state.high_risk_roads
)

col3.metric(
    "Roads Analysed",
    st.session_state.roads_analysed
)

# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "PitFinder | AI-Powered Pothole Detection System"
)
