import json
import os
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="VoiceCare | Customer Support Analytics",
    page_icon="🎙️",
    layout="wide",
)

# Load custom CSS
css_path = os.path.join(os.path.dirname(__file__), "assets", "style.css")
if os.path.exists(css_path):
    with open(css_path, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Load precomputed demonstration dataset
DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "conversations.json")
with open(DATA_PATH, "r", encoding="utf-8") as f:
    df = pd.DataFrame(json.load(f))

# Sidebar Navigation
with st.sidebar:
    st.title("🎙️ VoiceCare")
    st.caption("Case Study No. 137 • B.Tech CSE")
    page = st.radio(
        "Navigation",
        [
            "Overview Dashboard",
            "Conversation History",
            "Sentiment Analytics",
            "Model Evaluation",
            "Dataset Information",
            "About Project",
        ],
    )

# ---------------------------------------------------------
# 1. OVERVIEW DASHBOARD
# ---------------------------------------------------------
if page == "Overview Dashboard":
    st.header("Overview Dashboard")
    st.caption("Enterprise Customer Support Analytics — Case Study No. 137")

    st.subheader("Company Case-Study Statistics (Historical Archive)")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Company Recordings", "90,000")
    c2.metric("Total Audio Hours", "12,000 Hours")
    c3.metric("Average Call Duration", "8 Minutes")
    c4.metric("Monthly Incoming Calls", "30,000")

    st.subheader("Demonstration Dataset Statistics (50 Preloaded Records)")
    pos_count = int((df["sentiment"] == "Positive").sum())
    neg_count = int((df["sentiment"] == "Negative").sum())
    neu_count = int((df["sentiment"] == "Neutral").sum())

    d1, d2, d3, d4 = st.columns(4)
    d1.metric("Demonstration Records", len(df))
    d2.metric("Positive Conversations", pos_count)
    d3.metric("Negative Conversations", neg_count)
    d4.metric("Neutral Conversations", neu_count)

    col1, col2 = st.columns(2)
    with col1:
        fig_pie = px.pie(
            df,
            names="sentiment",
            title="Sentiment Distribution (50 Demo Records)",
            hole=0.4,
            color="sentiment",
            color_discrete_map={"Positive": "#16A34A", "Negative": "#DC2626", "Neutral": "#64748B"},
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    with col2:
        lang_counts = df["language"].value_counts().reset_index()
        lang_counts.columns = ["Language", "Count"]
        fig_lang = px.bar(lang_counts, x="Language", y="Count", title="Language Distribution", color="Language")
        st.plotly_chart(fig_lang, use_container_width=True)

    st.subheader("Recent Analysed Calls")
    st.dataframe(
        df[["conversation_id", "customer_name", "call_date", "language", "main_issue", "sentiment"]].head(8),
        use_container_width=True,
        hide_index=True,
    )

# ---------------------------------------------------------
# 2. CONVERSATION HISTORY (Simulated STT & Sentiment View)
# ---------------------------------------------------------
elif page == "Conversation History":
    st.header("Conversation Database")
    st.caption("Browse preloaded company call records and inspect simulated Speech-to-Text & Sentiment results.")

    f1, f2, f3, f4 = st.columns(4)
    search_query = f1.text_input("Search by Call ID or Customer Name")
    sent_filter = f2.multiselect("Filter by Sentiment", ["Positive", "Negative", "Neutral"])
    lang_filter = f3.multiselect("Filter by Language", ["English", "Hindi", "Marathi"])
    issue_filter = f4.multiselect("Filter by Issue", sorted(df["main_issue"].unique().tolist()))

    filtered = df.copy()
    if search_query:
        q = search_query.lower()
        filtered = filtered[
            filtered["conversation_id"].str.lower().str.contains(q)
            | filtered["customer_name"].str.lower().str.contains(q)
        ]
    if sent_filter:
        filtered = filtered[filtered["sentiment"].isin(sent_filter)]
    if lang_filter:
        filtered = filtered[filtered["language"].isin(lang_filter)]
    if issue_filter:
        filtered = filtered[filtered["main_issue"].isin(issue_filter)]

    st.caption(f"Showing {len(filtered)} of {len(df)} demonstration records")
    st.dataframe(
        filtered[["conversation_id", "customer_name", "call_date", "call_duration", "language", "main_issue", "sentiment"]],
        use_container_width=True,
        hide_index=True,
    )

    if not filtered.empty:
        st.markdown("---")
        selected_id = st.selectbox("Select a Conversation ID", filtered["conversation_id"].tolist())
        if st.button("View Analysis", type="primary"):
            st.session_state["selected_call"] = selected_id

        active_id = st.session_state.get("selected_call")
        if active_id and active_id in filtered["conversation_id"].values:
            row = filtered[filtered["conversation_id"] == active_id].iloc[0]
            st.subheader(f"Call Analysis — {row['conversation_id']} ({row['customer_name']})")
            st.info("Note: The results below are simulated/precomputed demonstration outputs from the company database.")

            s1, s2, s3 = st.columns(3)
            s1.metric("Original Call Recording", "Available in Company DB")
            s2.metric("Speech-to-Text Status", "Completed (Simulated)")
            s3.metric("Detected Language", row["language"])

            st.markdown("**Transcribed Conversation:**")
            st.markdown(f'<div class="transcript-box">{row["transcription"]}</div>', unsafe_allow_html=True)

            r1, r2, r3 = st.columns(3)
            r1.metric("Sentiment Analysis Result", row["sentiment"])
            r2.metric("Customer Satisfaction", row["customer_satisfaction"])
            r3.metric("Confidence Score", f"{row['confidence_score'] * 100:.0f}%")

# ---------------------------------------------------------
# 3. SENTIMENT ANALYTICS
# ---------------------------------------------------------
elif page == "Sentiment Analytics":
    st.header("Sentiment Analytics")
    st.caption("Interactive analytics generated from the 50 preloaded demonstration records.")

    lang_sel = st.multiselect("Filter Analytics by Language", ["English", "Hindi", "Marathi"], default=["English", "Hindi", "Marathi"])
    adf = df[df["language"].isin(lang_sel)] if lang_sel else df

    total = len(adf)
    sat_pct = round((adf["customer_satisfaction"] == "Satisfied").sum() / total * 100, 1) if total else 0.0
    neg_pct = round((adf["sentiment"] == "Negative").sum() / total * 100, 1) if total else 0.0

    m1, m2, m3 = st.columns(3)
    m1.metric("Filtered Conversations", total)
    m2.metric("Customer Satisfaction %", f"{sat_pct}%")
    m3.metric("Negative Sentiment %", f"{neg_pct}%")

    c1, c2 = st.columns(2)
    with c1:
        lang_sent = adf.groupby(["language", "sentiment"]).size().reset_index(name="Count")
        st.plotly_chart(
            px.bar(lang_sent, x="language", y="Count", color="sentiment", barmode="group", title="Language-wise Sentiment Distribution"),
            use_container_width=True,
        )
    with c2:
        complaints = adf[adf["sentiment"] == "Negative"]["main_issue"].value_counts().reset_index()
        complaints.columns = ["Issue", "Count"]
        st.plotly_chart(
            px.bar(complaints, x="Issue", y="Count", title="Most Common Customer Complaints", color="Issue"),
            use_container_width=True,
        )

    # Sentiment Trend over Call Date
    adf_trend = adf.copy()
    adf_trend["Date"] = pd.to_datetime(adf_trend["call_date"]).dt.date
    trend = adf_trend.groupby(["Date", "sentiment"]).size().reset_index(name="Count")
    st.plotly_chart(
        px.line(trend, x="Date", y="Count", color="sentiment", markers=True, title="Sentiment Trends Over Time"),
        use_container_width=True,
    )

    csv_data = adf.to_csv(index=False).encode("utf-8")
    st.download_button("Download Filtered Report (CSV)", csv_data, "voicecare_analytics.csv", "text/csv")

# ---------------------------------------------------------
# 4. MODEL EVALUATION
# ---------------------------------------------------------
elif page == "Model Evaluation":
    st.header("Model Evaluation (Case Study 137)")
    st.caption("Pre-evaluated benchmark results provided by Case Study No. 137:")

    models_df = pd.DataFrame([
        {"Model": "Model A", "Word Error Rate (%)": 18, "Sentiment Accuracy (%)": 78},
        {"Model": "Model B", "Word Error Rate (%)": 12, "Sentiment Accuracy (%)": 86},
        {"Model": "Model C", "Word Error Rate (%)": 9, "Sentiment Accuracy (%)": 91},
    ])
    st.dataframe(models_df, use_container_width=True, hide_index=True)
    st.success("Best-Performing Model: **Model C** (Lowest WER: 9%, Highest Sentiment Accuracy: 91%)")

    c1, c2 = st.columns(2)
    c1.plotly_chart(px.bar(models_df, x="Model", y="Word Error Rate (%)", title="Word Error Rate (Lower is Better)"), use_container_width=True)
    c2.plotly_chart(px.bar(models_df, x="Model", y="Sentiment Accuracy (%)", title="Sentiment Accuracy (Higher is Better)"), use_container_width=True)

# ---------------------------------------------------------
# 5. DATASET INFORMATION
# ---------------------------------------------------------
elif page == "Dataset Information":
    st.header("Dataset Information (Case Study 137)")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Conversations", "90,000")
    c2.metric("Average Duration", "8 Minutes")
    c3.metric("Total Audio Hours", "12,000 Hours")
    c4.metric("Languages", "EN, HI, MR")

    st.code("Total Audio Minutes = 90,000 × 8 = 720,000 minutes\nTotal Audio Hours   = 720,000 / 60 = 12,000 hours")
    st.markdown(
        """
        **Key Challenges in Customer Support Audio:**
        - **Background Noise:** Traffic, office chatter, and poor telephone audio quality reduce ASR accuracy.
        - **Different Accents:** Regional pronunciations in English, Hindi, and Marathi require multilingual models.
        """
    )

# ---------------------------------------------------------
# 6. ABOUT PROJECT
# ---------------------------------------------------------
elif page == "About Project":
    st.header("About VoiceCare")
    st.markdown(
        """
        - **Project Name:** VoiceCare – Speech-to-Text and Sentiment Analysis Platform
        - **Case Study:** 137 | **Industry:** Customer Service
        - **Subjects:** Natural Language Processing, Speech Recognition, Sentiment Analysis, Deep Learning
        - **Workflow:** `Company Call Database → Simulated Speech-to-Text → Sentiment Analysis → Customer Satisfaction Analytics`
        """
    )
