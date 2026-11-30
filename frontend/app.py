import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="ClauseIQ",
    page_icon="📑",
    layout="wide",
)


# ---------------------------
# STYLING
# ---------------------------

st.markdown(
    """
    <style>

    .stApp {
        background-color: #0B1120;
        color: #E5E7EB;
    }

    [data-testid="stSidebar"] {
        background-color: #111827;
    }

    [data-testid="stSidebar"] * {
        color: #E5E7EB;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3 {
        color: #F9FAFB;
    }

    .brand {
        font-size: 28px;
        font-weight: 800;
        color: #FFFFFF;
        letter-spacing: -1px;
    }

    .brand-accent {
        color: #818CF8;
    }

    .subtitle {
        color: #9CA3AF;
        font-size: 14px;
    }

    .metric-card {
        background: #111827;
        padding: 20px;
        border-radius: 14px;
        border: 1px solid #1F2937;
        margin-bottom: 10px;
    }

    .risk-high {
        background: rgba(239, 68, 68, 0.12);
        border: 1px solid rgba(239, 68, 68, 0.4);
        border-radius: 10px;
        padding: 8px 12px;
        color: #FCA5A5;
        font-weight: 700;
    }

    .risk-medium {
        background: rgba(245, 158, 11, 0.12);
        border: 1px solid rgba(245, 158, 11, 0.4);
        border-radius: 10px;
        padding: 8px 12px;
        color: #FCD34D;
        font-weight: 700;
    }

    .risk-low {
        background: rgba(34, 197, 94, 0.12);
        border: 1px solid rgba(34, 197, 94, 0.4);
        border-radius: 10px;
        padding: 8px 12px;
        color: #86EFAC;
        font-weight: 700;
    }

    div[data-testid="stMetric"] {
        background: #111827;
        border: 1px solid #1F2937;
        padding: 15px;
        border-radius: 12px;
    }

    div[data-testid="stMetricLabel"] {
        color: #9CA3AF;
    }

    div[data-testid="stMetricValue"] {
        color: #FFFFFF;
    }

    .stButton button {
        border-radius: 10px;
        height: 48px;
        font-weight: 600;
    }

    div[data-testid="stExpander"] {
        background-color: #111827;
        border: 1px solid #1F2937;
        border-radius: 12px;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------
# SIDEBAR
# ---------------------------

with st.sidebar:

    st.markdown(
        """
        <div class="brand">
            Clause<span class="brand-accent">IQ</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<p class="subtitle">AI Contract Intelligence</p>',
        unsafe_allow_html=True,
    )

    st.divider()

    st.markdown("### Workspace")

    st.markdown("📄 Contract Analysis")

    st.markdown("🔍 Risk Detection")

    st.divider()

    st.caption("ClauseIQ MVP · v0.1")

    st.caption("AI-assisted contract review")


# ---------------------------
# HEADER
# ---------------------------

st.markdown(
    """
    # Contract Intelligence

    Analyze contracts, extract key information, and identify
    potential risks with AI.
    """
)

st.markdown(
    '<p class="subtitle">Upload an agreement to get started.</p>',
    unsafe_allow_html=True,
)

st.divider()


# ---------------------------
# UPLOAD
# ---------------------------

uploaded_file = st.file_uploader(
    "Upload your contract",
    type=["pdf"],
)

if uploaded_file:

    st.success(f"📄 {uploaded_file.name}")

    col1, col2 = st.columns(2)

    with col1:

        extract_button = st.button(
            "Extract Contract Details",
            type="primary",
            use_container_width=True,
        )

    with col2:

        risk_button = st.button(
            "Analyze Contract Risks",
            use_container_width=True,
        )


    # ---------------------------
    # EXTRACTION
    # ---------------------------

    if extract_button:

        with st.spinner("Extracting contract information..."):

            try:

                response = requests.post(
                    f"{API_URL}/contracts/analyze",
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            "application/pdf",
                        )
                    },
                    timeout=300,
                )

                response.raise_for_status()

                st.session_state["contract_result"] = response.json()

            except requests.exceptions.Timeout:

                st.error("Analysis timed out.")

            except requests.exceptions.RequestException as e:

                st.error(f"API request failed: {e}")

            except Exception as e:

                st.error(f"Something went wrong: {e}")


    # ---------------------------
    # RISK ANALYSIS
    # ---------------------------

    if risk_button:

        with st.spinner("Analyzing contractual risks..."):

            try:

                response = requests.post(
                    f"{API_URL}/contracts/analyze-risks",
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            "application/pdf",
                        )
                    },
                    timeout=300,
                )

                response.raise_for_status()

                st.session_state["risk_result"] = response.json()

            except requests.exceptions.Timeout:

                st.error("Risk analysis timed out.")

            except requests.exceptions.RequestException as e:

                st.error(f"Risk analysis failed: {e}")

            except Exception as e:

                st.error(f"Something went wrong: {e}")


# ---------------------------
# EXTRACTION RESULTS
# ---------------------------

result = st.session_state.get("contract_result")

if result:

    st.divider()

    st.markdown("## Contract Overview")

    st.markdown(
        f'<p class="subtitle">{result["document_name"]}</p>',
        unsafe_allow_html=True,
    )

    display_fields = [
        "contract_type",
        "parties",
        "agreement_date",
        "effective_date",
        "expiration_date",
        "payment_terms",
        "renewal_terms",
        "termination_terms",
        "governing_law",
        "liability_terms",
        "confidentiality_terms",
        "dispute_resolution",
        "obligations",
    ]

    labels = {
        "contract_type": "Contract Type",
        "parties": "Parties",
        "agreement_date": "Agreement Date",
        "effective_date": "Effective Date",
        "expiration_date": "Expiration Date",
        "payment_terms": "Payment Terms",
        "renewal_terms": "Renewal Terms",
        "termination_terms": "Termination Terms",
        "governing_law": "Governing Law",
        "liability_terms": "Liability",
        "confidentiality_terms": "Confidentiality",
        "dispute_resolution": "Dispute Resolution",
        "obligations": "Obligations",
    }

    found_count = sum(
        1
        for key in display_fields
        if result.get(key, {}).get("status") == "found"
    )

    review_count = sum(
        1
        for key in display_fields
        if result.get(key, {}).get("status") == "needs_review"
    )

    not_found_count = sum(
        1
        for key in display_fields
        if result.get(key, {}).get("status") == "not_found"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Fields extracted",
        found_count,
    )

    col2.metric(
        "Needs review",
        review_count,
    )

    col3.metric(
        "Not found",
        not_found_count,
    )

    st.markdown("### Extracted Details")

    for field_name in display_fields:

        field = result.get(field_name, {})

        if not field:
            continue

        value = field.get("value")
        status = field.get("status", "not_found")
        evidence = field.get("evidence", [])
        confidence = field.get("confidence")

        with st.expander(
            f"{labels[field_name]} · {status.upper()}"
        ):

            if value:

                st.write(value)

            else:

                st.write("Information not found.")

            if confidence is not None:

                st.caption(
                    f"Model confidence: {confidence:.0%}"
                )

            if evidence:

                st.markdown("#### Supporting Evidence")

                for item in evidence:

                    st.caption(
                        f"Page {item['page_number']}"
                    )

                    st.markdown(
                        f"> {item['text']}"
                    )

            if status == "needs_review":

                st.warning("Human review recommended.")

            elif status == "not_found":

                st.info("No information identified.")


# ---------------------------
# RISK RESULTS
# ---------------------------

risk_result = st.session_state.get("risk_result")

if risk_result:

    st.divider()

    st.markdown("## Risk Assessment")

    risks = risk_result.get("risks", [])

    if not risks:

        st.success("No significant risks identified.")

    else:

        high_risks = sum(
            risk["risk_level"] == "high"
            for risk in risks
        )

        medium_risks = sum(
            risk["risk_level"] == "medium"
            for risk in risks
        )

        low_risks = sum(
            risk["risk_level"] == "low"
            for risk in risks
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "High Risk",
            high_risks,
        )

        col2.metric(
            "Medium Risk",
            medium_risks,
        )

        col3.metric(
            "Low Risk",
            low_risks,
        )

        st.markdown("### Identified Risks")

        for risk in risks:

            level = risk["risk_level"].lower()

            with st.expander(
                f"{level.upper()} · {risk['title']}",
                expanded=level == "high",
            ):

                st.markdown(
                    f'<div class="risk-{level}">'
                    f'{level.upper()} RISK'
                    f'</div>',
                    unsafe_allow_html=True,
                )

                st.markdown("#### Issue")

                st.write(risk["description"])

                st.markdown("#### Potential Impact")

                st.write(risk["impact"])

                st.markdown("#### Recommendation")

                st.write(risk["recommendation"])

                evidence = risk.get("evidence", [])

                if evidence:

                    st.markdown("#### Contract Evidence")

                    for item in evidence:

                        st.caption(
                            f"Page {item['page_number']}"
                        )

                        st.markdown(
                            f"> {item['text']}"
                        )

    st.caption(
        "AI-generated analysis. This is not legal advice "
        "and should be reviewed by a qualified professional."
    )


# ---------------------------
# FOOTER
# ---------------------------

if result or risk_result:

    st.divider()

    st.caption(
        "ClauseIQ · AI-powered contract intelligence"
    )