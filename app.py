import streamlit as st
import pandas as pd
from datetime import datetime

# PAGE SETTINGS
st.set_page_config(
    page_title="EcoSort AI",
    page_icon="♻️",
    layout="wide"
)

# SESSION HISTORY
if "waste_history" not in st.session_state:
    st.session_state.waste_history = []

# TITLE
st.title("♻️ EcoSort AI")
st.subheader("Smart Waste Management System")

st.write(
    "Identify waste categories and discover "
    "the correct disposal and recycling methods."
)

st.divider()

# SIDEBAR
st.sidebar.title("🌱 EcoSort AI")

page = st.sidebar.radio(
    "Select Menu",
    ["Dashboard", "Waste Classification", "History", "About"]
)

# WASTE INFORMATION
waste_info = {
    "Plastic": {
        "bin": "Blue recycling bin",
        "advice": "Clean plastic bottles and containers before recycling."
    },
    "Paper": {
        "bin": "Blue recycling bin",
        "advice": "Keep paper clean and dry for recycling."
    },
    "Glass": {
        "bin": "Glass recycling collection",
        "advice": "Separate glass bottles and jars carefully."
    },
    "Metal": {
        "bin": "Metal recycling collection",
        "advice": "Collect aluminium cans and metal containers separately."
    },
    "Organic": {
        "bin": "Green wet-waste bin",
        "advice": "Convert food and vegetable waste into compost."
    },
    "Other": {
        "bin": "Appropriate general waste collection",
        "advice": "Check local disposal rules before throwing away."
    }
}

# DASHBOARD
if page == "Dashboard":

    st.header("📊 EcoSort Dashboard")

    total = len(st.session_state.waste_history)

    counts = {}

    for item in st.session_state.waste_history:
        category = item["Category"]
        counts[category] = counts.get(category, 0) + 1

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Waste Records", total)
    col2.metric("Waste Categories", len(counts))
    col3.metric("System Status", "Active")

    st.divider()

    st.subheader("♻️ Waste Categories")

    for category in waste_info:
        st.write("•", category)

    if counts:
        st.subheader("Waste Category Statistics")
        st.bar_chart(pd.Series(counts))

    else:
        st.info("Classify some waste to view statistics.")

# WASTE CLASSIFICATION
elif page == "Waste Classification":

    st.header("🔍 Waste Classification")

    st.write("Upload a waste image and select its category.")

    uploaded_file = st.file_uploader(
        "Upload Waste Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:
        st.image(
            uploaded_file,
            caption="Uploaded Waste Image",
            width=300
        )

    category = st.selectbox(
        "Select Waste Category",
        list(waste_info.keys())
    )

    if st.button("Classify Waste", use_container_width=True):

        information = waste_info[category]

        st.success("Waste category: " + category)

        st.subheader("♻️ Disposal Recommendation")

        st.write("Recommended bin:", information["bin"])

        st.info(information["advice"])

        st.session_state.waste_history.append({
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "Category": category,
            "Image": uploaded_file.name if uploaded_file else "Not uploaded"
        })

        st.success("Waste record saved successfully!")

    st.caption(
        "Basic version: category is selected manually. "
        "Uploading an image does not automatically identify waste."
    )

# HISTORY
elif page == "History":

    st.header("📚 Waste Classification History")

    if st.session_state.waste_history:

        history = pd.DataFrame(
            st.session_state.waste_history
        )

        st.dataframe(
            history,
            use_container_width=True
        )

        csv = history.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Waste Report",
            csv,
            "ecosort_report.csv",
            "text/csv"
        )

        if st.button("Clear History"):
            st.session_state.waste_history = []
            st.rerun()

    else:
        st.info("No waste records available yet.")

# ABOUT
elif page == "About":

    st.header("ℹ️ About EcoSort AI")

    st.write("""
    EcoSort AI is a basic smart waste management
    educational project.

    Main objectives:

    1. Organize waste into categories.
    2. Promote recycling.
    3. Recommend proper disposal methods.
    4. Maintain waste classification records.
    5. Support environmental awareness.
    """)

    st.success("Developed using Python and Streamlit.")

# FOOTER
st.divider()

st.caption(
    "EcoSort AI | Smart Waste Management System"
)