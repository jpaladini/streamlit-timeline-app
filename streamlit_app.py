import streamlit as st
from streamlit_timeline import timeline

# ---------------------------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Ops Analytics Platform Evolution",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------------------
# Custom Page Styling
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    .stApp {
        background-color: #F7F8FA;
    }
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 0rem;
    }
    .timeline-header {
        text-align: center;
        padding: 1rem 0 0.25rem 0;
    }
    .timeline-header h1 {
        color: #1B2A4A;
        font-family: 'Georgia', 'Times New Roman', serif;
        font-weight: 400;
        font-size: 1.75rem;
        letter-spacing: 0.3px;
        margin-bottom: 0.25rem;
    }
    .timeline-header .subtitle {
        color: #64748B;
        font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif;
        font-size: 0.95rem;
        font-weight: 300;
    }
    .timeline-header hr {
        border: none;
        border-top: 1.5px solid #E2E8F0;
        margin: 0.75rem auto;
        width: 80%;
    }
    .era-legend {
        display: flex;
        justify-content: center;
        gap: 2rem;
        padding: 0.25rem 0 1rem 0;
        flex-wrap: wrap;
    }
    .era-item {
        display: flex;
        align-items: center;
        gap: 0.4rem;
        font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif;
        font-size: 0.8rem;
        color: #475569;
    }
    .era-dot {
        width: 10px;
        height: 10px;
        border-radius: 2px;
        display: inline-block;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="timeline-header">
        <h1>Operations Analytics Platform Evolution&ensp;|&ensp;2015 – 2026+</h1>
        <p class="subtitle">
            A decade of resourceful building, critical delivery under pressure,
            and disciplined governance at scale
        </p>
        <hr/>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Era Legend
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="era-legend">
        <div class="era-item">
            <span class="era-dot" style="background:#1E3A5F;"></span>
            Foundation (2015–2018)
        </div>
        <div class="era-item">
            <span class="era-dot" style="background:#1B5062;"></span>
            Regulatory Pressure (2019–2021)
        </div>
        <div class="era-item">
            <span class="era-dot" style="background:#2D3561;"></span>
            Governed Scale (2022–2024)
        </div>
        <div class="era-item">
            <span class="era-dot" style="background:#5C4A28;"></span>
            Modernization &amp; Convergence (2025+)
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Color Palette
# ---------------------------------------------------------------------------
TITLE_BG = "#0F2439"
ERA_1_BG = "#1E3A5F"  # Steel Navy    — Foundation
ERA_2_BG = "#1B5062"  # Dark Teal     — Regulatory Pressure
ERA_3_BG = "#2D3561"  # Deep Indigo   — Governed Scale
ERA_4_BG = "#5C4A28"  # Bronze        — Modernization & Convergence

# ---------------------------------------------------------------------------
# Timeline Data  (TimelineJS JSON format)
# ---------------------------------------------------------------------------
timeline_data = {
    # -- Title Slide --------------------------------------------------------
    "title": {
        "text": {
            "headline": (
                "Operations Analytics"
                "<br/>"
                "<small style='font-weight:300;opacity:0.85;'>"
                "Platform Evolution"
                "</small>"
            ),
            "text": (
                "<p style='font-size:16px;line-height:1.6;opacity:0.9;'>"
                "From shared SQL access to enterprise-ready analytics &mdash; "
                "a story of resourcefulness, critical delivery under pressure, "
                "disciplined governance, and readiness for what comes next."
                "</p>"
            ),
        },
        "background": {"color": TITLE_BG},
    },
    # -- Eras (colored bands on the navigation bar) -------------------------
    "eras": [
        {
            "start_date": {"year": "2015", "month": "1"},
            "end_date": {"year": "2018", "month": "12"},
            "text": {"headline": "Foundation"},
        },
        {
            "start_date": {"year": "2019", "month": "1"},
            "end_date": {"year": "2021", "month": "12"},
            "text": {"headline": "Regulatory Pressure"},
        },
        {
            "start_date": {"year": "2022", "month": "1"},
            "end_date": {"year": "2024", "month": "12"},
            "text": {"headline": "Governed Scale"},
        },
        {
            "start_date": {"year": "2025", "month": "1"},
            "end_date": {"year": "2027", "month": "12"},
            "text": {"headline": "Modernization & Convergence"},
        },
    ],
    # -- Events -------------------------------------------------------------
    "events": [
        # ── Era 1: Foundation (2015-2018) ─────────────────────────────
        {
            "start_date": {"year": "2015"},
            "text": {
                "headline": "Shared SQL Access",
                "text": (
                    "<p>Analysts gain access to corporate shared SQL servers "
                    "for ad-hoc querying and analysis &mdash; the first step "
                    "toward building self-service data capability within "
                    "Operations.</p>"
                ),
            },
            "background": {"color": ERA_1_BG},
        },
        {
            "start_date": {"year": "2017"},
            "text": {
                "headline": "First SSRS Reports",
                "text": (
                    "<p>Team begins hosting SSRS reports on shared "
                    "infrastructure, establishing early self-service reporting "
                    "capability and demonstrating analytical value to "
                    "stakeholders.</p>"
                ),
            },
            "background": {"color": ERA_1_BG},
        },
        {
            "start_date": {"year": "2018"},
            "text": {
                "headline": "The Pivot",
                "text": (
                    "<p>Shared SQL servers retired due to cost pressures. "
                    "Team secures funding for a <strong>dedicated SQL "
                    "Server</strong> &mdash; Teresa and Sid Holland "
                    "instrumental in the acquisition. Begins building "
                    "connections to SharePoint and forging relationships "
                    "with DBA and application teams across the enterprise.</p>"
                ),
            },
            "background": {"color": ERA_1_BG},
        },
        # ── Era 2: Regulatory Pressure (2019-2021) ───────────────────
        {
            "start_date": {"year": "2019"},
            "text": {
                "headline": "Compute &amp; Storage",
                "text": (
                    "<p>SQL Server evolves beyond reporting &mdash; "
                    "repurposed for <strong>large-scale data processing and "
                    "storage</strong>, establishing the backbone of the "
                    "team's growing data infrastructure.</p>"
                ),
            },
            "background": {"color": ERA_2_BG},
        },
        {
            "start_date": {"year": "2020"},
            "text": {
                "headline": "Tableau Arrives + NSA Mandate",
                "text": (
                    "<p>Tableau adopted and immediately stress-tested by the "
                    "<strong>NJ Out-of-Network No Surprises Act</strong> "
                    "implementation. Team delivers critical regulatory "
                    "reporting with existing resources &mdash; no additional "
                    "headcount or budget.</p>"
                ),
            },
            "background": {"color": ERA_2_BG},
        },
        {
            "start_date": {"year": "2021"},
            "text": {
                "headline": "NCOMPASS",
                "text": (
                    "<p>Massive enterprise initiative absorbed with "
                    "<strong>no additional resources or training</strong>. "
                    "Infrastructure and team processes prove resilient under "
                    "significant pressure. Successful delivery.</p>"
                ),
            },
            "background": {"color": ERA_2_BG},
        },
        # ── Era 3: Governed Scale (2022-2024) ────────────────────────
        {
            "start_date": {"year": "2022"},
            "text": {
                "headline": "Centralized Governance",
                "text": (
                    "<p>Formalization of a <strong>governed data source "
                    "strategy</strong>. Managed pipelines established from "
                    "source applications &mdash; including external "
                    "systems &mdash; through SQL Server to Tableau.</p>"
                ),
            },
            "background": {"color": ERA_3_BG},
        },
        {
            "start_date": {"year": "2023"},
            "text": {
                "headline": "The 7 Sources",
                "text": (
                    "<p>Core governed data sources crystallize. These "
                    "<strong>7 foundational sources</strong> go on to drive "
                    "300,000+ views and power 1,000+ workbooks across the "
                    "organization.</p>"
                ),
            },
            "background": {"color": ERA_3_BG},
        },
        {
            "start_date": {"year": "2024"},
            "text": {
                "headline": "Platform Maturity",
                "text": (
                    "<p><strong>400+ data sources</strong> · 1,300+ "
                    "workbooks · 5,000+ views · hundreds of daily "
                    "subscriptions. Operational speed maintained through "
                    "controlled, governed architecture.</p>"
                ),
            },
            "background": {"color": ERA_3_BG},
        },
        # ── Era 4: Modernization & Convergence (2025+) ───────────────
        {
            "start_date": {"year": "2025"},
            "text": {
                "headline": "DevOps &amp; AI",
                "text": (
                    "<p>CI/CD pipelines introduced via <strong>Azure "
                    "DevOps</strong>. Microsoft Copilot integrated for work "
                    "item creation and lifecycle management &mdash; "
                    "accelerating delivery while maintaining governance.</p>"
                ),
            },
            "background": {"color": ERA_4_BG},
        },
        {
            "start_date": {"year": "2026"},
            "display_date": "2026+",
            "text": {
                "headline": "Enterprise Convergence",
                "text": (
                    "<p>Positioned to integrate with Analytics division "
                    "systems &mdash; <strong>Databricks, Snowflake, Alation, "
                    "Power BI, and Fabric</strong> &mdash; while preserving "
                    "the operational agility and delivery speed that defines "
                    "this team.</p>"
                ),
            },
            "background": {"color": ERA_4_BG},
        },
    ],
}

# ---------------------------------------------------------------------------
# Render Timeline
# ---------------------------------------------------------------------------
timeline(timeline_data, height=700)
