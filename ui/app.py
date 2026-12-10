
import streamlit as st
import requests

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="CoSpark - AI Support Assistant",
    page_icon="✨",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000/tickets/analyze"

# ---------------------------------
# CUSTOM STYLING
# ---------------------------------

st.markdown("""
<style>
.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #2563EB;
}
.subtitle {
    font-size: 17px;
    color: #64748B;
}
.result-card {
    padding: 18px;
    border-radius: 12px;
    background-color: #F1F5F9;
    margin-bottom: 12px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------
# HEADER
# ---------------------------------

st.markdown(
    '<div class="main-title">✨ CoSpark</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Intelligent IT Ticket Analysis and Resolution Assistant</div>',
    unsafe_allow_html=True
)

st.divider()

st.subheader("Submit Your IT Support Ticket")

st.write(
    "Describe your technical issue. CoSpark will analyze "
    "the ticket and generate troubleshooting recommendations."
)

# ---------------------------------
# TICKET INPUT
# ---------------------------------

ticket_text = st.text_area(
    "Describe your issue",
    placeholder="Example: My laptop is connected to Wi-Fi, but I cannot access the internet...",
    height=150
)

# ---------------------------------
# ANALYZE BUTTON
# ---------------------------------

if st.button("Analyze Ticket", type="primary", use_container_width=True):

    if len(ticket_text.strip()) < 5:
        st.warning("Please enter a valid ticket description.")

    else:
        with st.spinner("CoSpark is analyzing your ticket..."):

            try:
                response = requests.post(
                    API_URL,
                    json={"ticket_text": ticket_text},
                    timeout=120
                )

                response.raise_for_status()
                result = response.json()

                st.success("Ticket analysis completed!")

                # ---------------------------------
                # CLASSIFICATION RESULTS
                # ---------------------------------

                st.subheader("Ticket Analysis")

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Ticket Type",
                        result.get("ticket_type", "Unknown")
                    )

                with col2:
                    st.metric(
                        "Priority",
                        result.get("priority", "Unknown")
                    )

                with col3:
                    st.metric(
                        "Confidence",
                        f'{result.get("confidence", 0) * 100:.1f}%'
                    )

                # ---------------------------------
                # STATUS
                # ---------------------------------

                status = result.get("status", "Unknown")
                review_reason = result.get("review_reason")

                st.subheader("Processing Status")

                if status.upper() == "REVIEW":
                    st.warning(f"Human Review Required: {status}")

                elif status.upper() == "ESCALATE":
                    st.error(f"Escalation Required: {status}")

                else:
                    st.success(f"Status: {status}")

                if review_reason:
                    st.info(review_reason)

                # ---------------------------------
                # INDIVIDUAL MODEL CONFIDENCE
                # ---------------------------------

                st.subheader("Model Confidence")

                col1, col2 = st.columns(2)

                with col1:
                    type_conf = result.get("type_confidence", 0)
                    st.write("Ticket Type Confidence")
                    st.progress(max(0.0, min(1.0, float(type_conf))))
                    st.caption(f"{float(type_conf) * 100:.1f}%")

                with col2:
                    priority_conf = result.get("priority_confidence", 0)
                    st.write("Priority Confidence")
                    st.progress(max(0.0, min(1.0, float(priority_conf))))
                    st.caption(f"{float(priority_conf) * 100:.1f}%")

                # ---------------------------------
                # AI RECOMMENDATION
                # ---------------------------------

                recommendation = result.get("recommendation", {})

                st.divider()
                st.subheader("AI Troubleshooting Recommendation")

                st.markdown("#### Problem Summary")
                st.write(
                    recommendation.get(
                        "problem_summary",
                        "No summary available."
                    )
                )

                st.markdown("#### Possible Root Causes")

                causes = recommendation.get(
                    "root_cause_possibilities", []
                )

                for cause in causes:
                    st.write(f"• {cause}")

                st.markdown("#### Troubleshooting Steps")

                steps = recommendation.get(
                    "troubleshooting_steps", []
                )

                for index, step in enumerate(steps, start=1):
                    st.write(f"**{index}.** {step}")

                st.markdown("#### Recommended Action")
                st.info(
                    recommendation.get(
                        "recommended_action",
                        "No recommended action available."
                    )
                )

                if recommendation.get("escalation_required"):
                    st.error(
                        "AI recommendation indicates escalation is required."
                    )

                    st.write(
                        recommendation.get("escalation_reason", "")
                    )

                else:
                    st.success(
                        "The AI recommendation does not indicate immediate escalation."
                    )

                # ---------------------------------
                # RAW RESPONSE FOR DEBUGGING
                # ---------------------------------

                with st.expander("View complete API response"):
                    st.json(result)

            except requests.exceptions.ConnectionError:
                st.error(
                    "Cannot connect to CoSpark backend. "
                    "Please make sure FastAPI is running."
                )

            except requests.exceptions.Timeout:
                st.error(
                    "The request timed out. Please try again."
                )

            except requests.exceptions.HTTPError:
                st.error(f"API Error: {response.status_code}")
                st.code(response.text)

            except Exception as error:
                st.error(f"Something went wrong: {error}")

# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.caption(
    "CoSpark | AI-powered IT Support Ticket Analysis "
    "and Resolution Assistant"
)