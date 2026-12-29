
from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Insurance Intelligence",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. CHARCOAL & SILVER COLOR PALETTE
# =========================================================

BG = "#17191D"
PANEL = "#22252B"
PANEL_LIGHT = "#2B2F36"
BORDER = "#3A3F47"

WHITE = "#F5F6F7"
SILVER = "#C5CBD3"
MUTED = "#929BA7"

TEAL = "#78B8AD"
LAVENDER = "#A99BCB"
STEEL = "#8FA7BD"
PALE = "#D9DEE5"
GREY = "#747E8B"

CHART_COLORS = [
    SILVER,
    TEAL,
    LAVENDER,
    STEEL,
    PALE
]

# =========================================================
# 3. PROJECT PATHS
# =========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "outputs" / "insurance_cleaned.csv"

# =========================================================
# 4. LOAD DATA
# =========================================================

@st.cache_data
def load_data(path):
    data = pd.read_csv(path)

    required_columns = [
        "age",
        "sex",
        "bmi",
        "children",
        "smoker",
        "region",
        "charges"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    numeric_columns = [
        "age", "bmi", "children", "charges"
    ]

    for column in numeric_columns:
        data[column] = pd.to_numeric(
            data[column],
            errors="coerce"
        )

    data = data.dropna(
        subset=required_columns
    ).copy()

    data["sex"] = data["sex"].astype(str).str.strip().str.lower()
    data["smoker"] = data["smoker"].astype(str).str.strip().str.lower()
    data["region"] = data["region"].astype(str).str.strip().str.lower()

    return data


try:
    df = load_data(DATA_FILE)

except FileNotFoundError:
    st.error(
        "Cleaned dataset not found. "
        "Run scripts/03_data_cleaning.py first."
    )
    st.stop()

except Exception as error:
    st.error(f"Data loading error: {error}")
    st.stop()

if df.empty:
    st.error("The dataset contains no valid records.")
    st.stop()

# =========================================================
# 5. GLOBAL CUSTOM CSS
# =========================================================

st.markdown(
    f"""
    <style>

    /* Main application */

    .stApp {{
        background: {BG};
        color: {WHITE};
    }}

    .main .block-container {{
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1500px;
    }}

    /* Sidebar */

    [data-testid="stSidebar"] {{
        background: #1D2025;
        border-right: 1px solid {BORDER};
    }}

    [data-testid="stSidebar"] * {{
        color: {WHITE};
    }}

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {{
        color: {WHITE};
    }}

    /* Typography */

    h1, h2, h3, h4 {{
        color: {WHITE} !important;
        letter-spacing: 0.2px;
    }}

    p, label, .stMarkdown {{
        color: {SILVER};
    }}

    /* Header */

    .dashboard-label {{
        color: {MUTED};
        font-size: 12px;
        font-weight: 600;
        letter-spacing: 3px;
        text-transform: uppercase;
        margin-bottom: 10px;
    }}

    .dashboard-title {{
        color: {WHITE};
        font-size: 36px;
        font-weight: 700;
        letter-spacing: 1px;
        margin-bottom: 4px;
    }}

    .dashboard-subtitle {{
        color: {MUTED};
        font-size: 14px;
        margin-bottom: 22px;
    }}

    .section-heading {{
        color: {SILVER};
        font-size: 17px;
        font-weight: 650;
        letter-spacing: 1px;
        margin-top: 15px;
        margin-bottom: 12px;
        text-transform: uppercase;
    }}

    /* Metric cards */

    [data-testid="stMetric"] {{
        background: {PANEL};
        border: 1px solid {BORDER};
        border-radius: 12px;
        padding: 19px 20px;
        min-height: 115px;
    }}

    [data-testid="stMetricLabel"] {{
        color: {MUTED} !important;
        font-size: 13px;
    }}

    [data-testid="stMetricValue"] {{
        color: {WHITE} !important;
        font-size: 27px;
        font-weight: 700;
    }}

    [data-testid="stMetricDelta"] {{
        color: {TEAL} !important;
    }}

    /* Select boxes and sliders */

    div[data-baseweb="select"] > div {{
        background-color: {PANEL};
        border-color: {BORDER};
    }}

    div[data-baseweb="popover"] {{
        background-color: {PANEL};
    }}

    /* Containers */

    div[data-testid="stVerticalBlockBorderWrapper"] {{
        border-color: {BORDER};
        border-radius: 12px;
    }}

    /* Buttons */

    .stDownloadButton button {{
        background: {PANEL_LIGHT};
        color: {WHITE};
        border: 1px solid {BORDER};
        border-radius: 8px;
    }}

    .stDownloadButton button:hover {{
        border-color: {SILVER};
        color: {WHITE};
    }}

    /* Tables */

    [data-testid="stDataFrame"] {{
        border: 1px solid {BORDER};
        border-radius: 8px;
    }}

    /* Divider */

    hr {{
        border-color: {BORDER};
    }}

    /* Footer */

    .dashboard-footer {{
        color: {MUTED};
        text-align: center;
        font-size: 12px;
        line-height: 1.8;
        padding-top: 25px;
        padding-bottom: 10px;
    }}

    </style>
    """,
    unsafe_allow_html=True
)

# =========================================================
# 6. PLOTLY THEME FUNCTION
# =========================================================

def style_chart(fig, height=390):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor=PANEL,
        plot_bgcolor=PANEL,
        font=dict(
            family="Arial",
            color=SILVER,
            size=12
        ),
        title=dict(
            font=dict(
                color=WHITE,
                size=16
            ),
            x=0.02,
            xanchor="left"
        ),
        height=height,
        margin=dict(
            l=25,
            r=25,
            t=65,
            b=35
        ),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color=SILVER)
        ),
        xaxis=dict(
            gridcolor=BORDER,
            zerolinecolor=BORDER,
            linecolor=BORDER
        ),
        yaxis=dict(
            gridcolor=BORDER,
            zerolinecolor=BORDER,
            linecolor=BORDER
        )
    )

    return fig


# =========================================================
# 7. DASHBOARD HEADER
# =========================================================

st.markdown(
    '<div class="dashboard-label">DATA ANALYTICS / INSURANCE</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="dashboard-title">INSURANCE INTELLIGENCE</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="dashboard-subtitle">'
    'Customer Cost Analysis | Business Performance | Interactive Analytics'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# =========================================================
# 8. SIDEBAR FILTERS
# =========================================================

st.sidebar.markdown("## ANALYSIS CONTROLS")
st.sidebar.caption("Refine the customer dataset")

st.sidebar.divider()

st.sidebar.markdown("### Customer Age")

age_min = int(df["age"].min())
age_max = int(df["age"].max())

age_range = st.sidebar.slider(
    "Age range",
    min_value=age_min,
    max_value=age_max,
    value=(age_min, age_max)
)

st.sidebar.markdown("### BMI")

bmi_min = float(df["bmi"].min())
bmi_max = float(df["bmi"].max())

bmi_range = st.sidebar.slider(
    "BMI range",
    min_value=bmi_min,
    max_value=bmi_max,
    value=(bmi_min, bmi_max),
    step=0.1
)

st.sidebar.markdown("### Gender")

gender_options = sorted(df["sex"].unique())

selected_gender = st.sidebar.multiselect(
    "Gender",
    options=gender_options,
    default=gender_options
)

st.sidebar.markdown("### Smoking Status")

smoking_options = sorted(df["smoker"].unique())

selected_smoking = st.sidebar.multiselect(
    "Smoking status",
    options=smoking_options,
    default=smoking_options
)

st.sidebar.markdown("### Region")

region_options = sorted(df["region"].unique())

selected_regions = st.sidebar.multiselect(
    "Region",
    options=region_options,
    default=region_options
)

st.sidebar.divider()

st.sidebar.caption(
    f"Dataset records: {len(df):,}"
)

if st.sidebar.button("Reset all filters", use_container_width=True):
    st.rerun()

# =========================================================
# 9. FILTER DATA
# =========================================================

filtered_df = df[
    df["age"].between(age_range[0], age_range[1])
    & df["bmi"].between(bmi_range[0], bmi_range[1])
    & df["sex"].isin(selected_gender)
    & df["smoker"].isin(selected_smoking)
    & df["region"].isin(selected_regions)
].copy()

if filtered_df.empty:
    st.warning(
        "No records match your selected filters. "
        "Adjust the filters in the sidebar."
    )
    st.stop()

# =========================================================
# 10. EXECUTIVE OVERVIEW
# =========================================================

st.markdown(
    '<div class="section-heading">Executive Overview</div>',
    unsafe_allow_html=True
)

total_customers = len(filtered_df)
average_charges = filtered_df["charges"].mean()
median_charges = filtered_df["charges"].median()
total_charges = filtered_df["charges"].sum()

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

kpi1.metric(
    "Total Customers",
    f"{total_customers:,}"
)

kpi2.metric(
    "Average Charges",
    f"${average_charges:,.2f}"
)

kpi3.metric(
    "Total Charges",
    f"${total_charges:,.2f}"
)

kpi4.metric(
    "Median Charges",
    f"${median_charges:,.2f}"
)

st.caption(
    f"Currently analyzing {total_customers:,} of {len(df):,} customer records."
)

st.divider()

# =========================================================
# 11. CHARGE DISTRIBUTION AND SMOKING ANALYSIS
# =========================================================

st.markdown(
    '<div class="section-heading">Insurance Cost Analysis</div>',
    unsafe_allow_html=True
)

left, right = st.columns(2, gap="large")

with left:
    fig = px.histogram(
        filtered_df,
        x="charges",
        nbins=35,
        title="Distribution of Insurance Charges",
        color_discrete_sequence=[SILVER],
        labels={
            "charges": "Insurance Charges ($)",
            "count": "Customers"
        }
    )

    fig.update_traces(
        marker_line_color=BG,
        marker_line_width=0.5
    )

    fig.update_layout(
        bargap=0.08
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

with right:
    smoking_data = (
        filtered_df.groupby("smoker")["charges"]
        .mean()
        .reset_index()
    )

    smoking_data["smoker_label"] = (
        smoking_data["smoker"]
        .map({"yes": "Smoker", "no": "Non-smoker"})
    )

    fig = px.bar(
        smoking_data,
        x="smoker_label",
        y="charges",
        color="smoker_label",
        title="Average Charges by Smoking Status",
        color_discrete_map={
            "Smoker": LAVENDER,
            "Non-smoker": TEAL
        },
        text_auto="$.2s",
        labels={
            "smoker_label": "Smoking Status",
            "charges": "Average Charges ($)"
        }
    )

    fig.update_layout(showlegend=False)

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

# =========================================================
# 12. AGE AND BMI ANALYSIS
# =========================================================

st.markdown(
    '<div class="section-heading">Customer Profile Analysis</div>',
    unsafe_allow_html=True
)

left, right = st.columns(2, gap="large")

with left:
    fig = px.scatter(
        filtered_df,
        x="age",
        y="charges",
        color="smoker",
        size="bmi",
        hover_data=[
            "sex",
            "region",
            "children"
        ],
        title="Age vs Insurance Charges",
        color_discrete_map={
            "yes": LAVENDER,
            "no": TEAL
        },
        labels={
            "age": "Customer Age",
            "charges": "Insurance Charges ($)",
            "smoker": "Smoker"
        }
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

with right:
    fig = px.scatter(
        filtered_df,
        x="bmi",
        y="charges",
        color="smoker",
        hover_data=[
            "age",
            "sex",
            "region"
        ],
        title="BMI vs Insurance Charges",
        color_discrete_map={
            "yes": LAVENDER,
            "no": TEAL
        },
        labels={
            "bmi": "Body Mass Index",
            "charges": "Insurance Charges ($)",
            "smoker": "Smoker"
        }
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

# =========================================================
# 13. REGIONAL ANALYSIS
# =========================================================

st.markdown(
    '<div class="section-heading">Regional Performance</div>',
    unsafe_allow_html=True
)

regional_data = (
    filtered_df.groupby("region")
    .agg(
        customers=("charges", "count"),
        average_charges=("charges", "mean"),
        total_charges=("charges", "sum")
    )
    .reset_index()
    .sort_values(
        "average_charges",
        ascending=False
    )
)

left, right = st.columns(2, gap="large")

with left:
    fig = px.bar(
        regional_data,
        x="region",
        y="average_charges",
        color="region",
        title="Average Charges by Region",
        color_discrete_sequence=CHART_COLORS,
        text_auto="$.2s",
        labels={
            "region": "Region",
            "average_charges": "Average Charges ($)"
        }
    )

    fig.update_layout(showlegend=False)

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

with right:
    fig = px.pie(
        regional_data,
        names="region",
        values="customers",
        title="Customer Distribution by Region",
        hole=0.62,
        color_discrete_sequence=CHART_COLORS
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label",
        marker=dict(
            line=dict(
                color=PANEL,
                width=3
            )
        )
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

# =========================================================
# 14. CUSTOMER COST SEGMENTATION
# =========================================================

st.markdown(
    '<div class="section-heading">Customer Cost Segmentation</div>',
    unsafe_allow_html=True
)

filtered_df["cost_segment"] = pd.cut(
    filtered_df["charges"],
    bins=[0, 10000, 20000, float("inf")],
    labels=[
        "Low Cost",
        "Medium Cost",
        "High Cost"
    ],
    include_lowest=True
)

segment_data = (
    filtered_df.groupby(
        "cost_segment",
        observed=False
    )
    .agg(
        customers=("charges", "count"),
        average_charges=("charges", "mean"),
        total_charges=("charges", "sum")
    )
    .reset_index()
)

segment_colors = {
    "Low Cost": TEAL,
    "Medium Cost": STEEL,
    "High Cost": LAVENDER
}

left, right = st.columns(2, gap="large")

with left:
    fig = px.bar(
        segment_data,
        x="cost_segment",
        y="customers",
        color="cost_segment",
        title="Customers by Cost Segment",
        color_discrete_map=segment_colors,
        text_auto=True,
        labels={
            "cost_segment": "Cost Segment",
            "customers": "Number of Customers"
        }
    )

    fig.update_layout(showlegend=False)

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

with right:
    fig = px.bar(
        segment_data,
        x="cost_segment",
        y="average_charges",
        color="cost_segment",
        title="Average Charges by Cost Segment",
        color_discrete_map=segment_colors,
        text_auto="$.2s",
        labels={
            "cost_segment": "Cost Segment",
            "average_charges": "Average Charges ($)"
        }
    )

    fig.update_layout(showlegend=False)

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

# =========================================================
# 15. FAMILY PROFILE ANALYSIS
# =========================================================

st.markdown(
    '<div class="section-heading">Family Profile Analysis</div>',
    unsafe_allow_html=True
)

children_data = (
    filtered_df.groupby("children")
    .agg(
        customers=("charges", "count"),
        average_charges=("charges", "mean")
    )
    .reset_index()
)

fig = px.bar(
    children_data,
    x="children",
    y="average_charges",
    color_discrete_sequence=[SILVER],
    title="Average Charges by Number of Children",
    text_auto="$.2s",
    labels={
        "children": "Number of Children",
        "average_charges": "Average Charges ($)"
    }
)

st.plotly_chart(
    style_chart(fig),
    use_container_width=True
)

# =========================================================
# 16. KEY BUSINESS INSIGHTS
# =========================================================

st.markdown(
    '<div class="section-heading">Business Insights</div>',
    unsafe_allow_html=True
)

smoker_average = filtered_df.loc[
    filtered_df["smoker"] == "yes",
    "charges"
].mean()

non_smoker_average = filtered_df.loc[
    filtered_df["smoker"] == "no",
    "charges"
].mean()

insight_col1, insight_col2 = st.columns(2)

with insight_col1:
    st.markdown("#### Smoking impact")

    if pd.notna(smoker_average) and pd.notna(non_smoker_average):
        difference = smoker_average - non_smoker_average

        st.metric(
            "Difference in average charges",
            f"${difference:,.2f}"
        )

        st.caption(
            f"Smokers: ${smoker_average:,.2f} | "
            f"Non-smokers: ${non_smoker_average:,.2f}"
        )
    else:
        st.info(
            "Both smoking groups must be selected "
            "to compare their average charges."
        )

with insight_col2:
    st.markdown("#### Regional finding")

    highest_region = regional_data.iloc[0]

    st.metric(
        "Highest average charge region",
        highest_region["region"].title()
    )

    st.caption(
        f"Average charges: "
        f"${highest_region['average_charges']:,.2f}"
    )

high_cost_count = (
    filtered_df["cost_segment"] == "High Cost"
).sum()

high_cost_percentage = (
    high_cost_count / total_customers * 100
)

st.markdown("#### High-cost customer profile")

st.metric(
    "High-cost customers",
    f"{high_cost_count:,}",
    f"{high_cost_percentage:.1f}% of filtered customers"
)

st.caption(
    "High-cost customers are defined by charges above $20,000. "
    "These are analytical cost categories, not clinical risk scores."
)

# =========================================================
# 17. DETAILED DATA TABLES
# =========================================================

st.divider()

st.markdown(
    '<div class="section-heading">Detailed Analysis</div>',
    unsafe_allow_html=True
)

tab1, tab2, tab3 = st.tabs([
    "Regional Data",
    "Cost Segments",
    "Customer Records"
])

with tab1:
    st.dataframe(
        regional_data.style.format({
            "average_charges": "${:,.2f}",
            "total_charges": "${:,.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )

with tab2:
    st.dataframe(
        segment_data.style.format({
            "average_charges": "${:,.2f}",
            "total_charges": "${:,.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )

with tab3:
    st.dataframe(
        filtered_df.drop(
            columns=["cost_segment"],
            errors="ignore"
        ),
        use_container_width=True,
        hide_index=True
    )

# =========================================================
# 18. DOWNLOAD FILTERED DATA
# =========================================================

st.divider()

st.markdown(
    '<div class="section-heading">Export Data</div>',
    unsafe_allow_html=True
)

download_df = filtered_df.drop(
    columns=["cost_segment"],
    errors="ignore"
)

csv_data = download_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Filtered Dataset (CSV)",
    data=csv_data,
    file_name="insurance_filtered_analysis.csv",
    mime="text/csv",
    use_container_width=False
)

# =========================================================
# 19. FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div class="dashboard-footer">
        INSURANCE INTELLIGENCE<br>
        CUSTOMER COST ANALYSIS & BUSINESS ANALYTICS<br><br>
        Developed using Python, Pandas, Streamlit and Plotly<br>
        Analytical cost categories are not clinical risk scores.
        Observational associations do not establish causation.
    </div>
    """,
    unsafe_allow_html=True
)
