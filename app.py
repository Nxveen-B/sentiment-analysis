import csv
import io

import streamlit as st
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="VADER Sentiment Studio",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# --------------------------------------------------
# CUSTOM DARK AI STUDIO THEME
# --------------------------------------------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

    :root {
        --bg: #0b1110;
        --surface: #121c19;
        --surface-2: #17231f;
        --border: #263a32;
        --accent: #4bd6a3;
        --accent-dark: #1e9c72;
        --text: #effaf5;
        --muted: #91a69c;
        --positive: #4bd6a3;
        --neutral: #a9b5bd;
        --negative: #ff7777;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(ellipse at 12% 0%, rgba(43, 183, 132, .13), transparent 34rem),
            radial-gradient(ellipse at 95% 20%, rgba(36, 117, 94, .08), transparent 28rem),
            var(--bg);
        color: var(--text);
    }

    .block-container {
        max-width: 1120px;
        padding-top: 2.5rem;
        padding-bottom: 4rem;
    }

    /* Header */

    .topbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 3.5rem;
        padding-bottom: 1rem;
        border-bottom: 1px solid rgba(145, 166, 156, .14);
    }

    .brand {
        display: flex;
        align-items: center;
        gap: .65rem;
        color: var(--text);
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        font-size: 1.05rem;
    }

    .brand-icon {
        display: grid;
        place-items: center;
        width: 34px;
        height: 34px;
        border-radius: 10px;
        color: #07140f;
        background: var(--accent);
        font-size: 1.1rem;
    }

    .status {
        color: var(--accent);
        border: 1px solid rgba(75, 214, 163, .25);
        background: rgba(75, 214, 163, .07);
        border-radius: 999px;
        padding: .35rem .75rem;
        font-size: .75rem;
        font-weight: 600;
    }

    /* Hero */

    .hero-kicker {
        color: var(--accent);
        font-size: .76rem;
        font-weight: 700;
        letter-spacing: .17em;
        text-transform: uppercase;
        margin-bottom: .9rem;
    }

    .hero-title {
        color: var(--text);
        font-family: 'Space Grotesk', sans-serif;
        font-size: clamp(2.5rem, 6vw, 4.2rem);
        font-weight: 700;
        letter-spacing: -.065em;
        line-height: 1.05;
        margin-bottom: 1rem;
    }

    .hero-title span {
        color: var(--accent);
    }

    .hero-copy {
        color: var(--muted);
        font-size: 1rem;
        line-height: 1.7;
        max-width: 600px;
        margin-bottom: 2rem;
    }

    /* Section headings */

    .section-heading {
        color: var(--text);
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.2rem;
        font-weight: 600;
        margin-bottom: .3rem;
    }

    .section-caption {
        color: var(--muted);
        font-size: .85rem;
        margin-bottom: 1.1rem;
    }

    /* Cards */

    div[data-testid="stForm"],
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(18, 28, 25, .88);
        border: 1px solid var(--border);
        border-radius: 16px;
    }

    div[data-testid="stMetric"] {
        background: var(--surface-2);
        border: 1px solid var(--border);
        border-radius: 13px;
        padding: 1rem;
    }

    div[data-testid="stMetricLabel"] {
        color: var(--muted);
    }

    div[data-testid="stMetricValue"] {
        color: var(--text);
        font-family: 'Space Grotesk', sans-serif;
    }

    /* Inputs */

    .stTextArea textarea {
        background: #0d1713 !important;
        color: var(--text) !important;
        border: 1px solid var(--border) !important;
        border-radius: 12px !important;
        line-height: 1.6;
    }

    .stTextArea textarea:focus {
        border-color: var(--accent) !important;
        box-shadow: 0 0 0 1px var(--accent) !important;
    }

    .stTextArea label {
        color: var(--text) !important;
        font-weight: 600;
    }

    /* Buttons */

    .stButton button,
    .stFormSubmitButton button,
    .stDownloadButton button {
        background: var(--accent) !important;
        color: #07140f !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
        min-height: 43px;
        transition: all .2s ease;
    }

    .stButton button:hover,
    .stFormSubmitButton button:hover,
    .stDownloadButton button:hover {
        background: #70e8bb !important;
        box-shadow: 0 0 22px rgba(75, 214, 163, .18);
        transform: translateY(-1px);
    }

    /* Tabs */

    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
        border-bottom: 1px solid var(--border);
    }

    .stTabs [data-baseweb="tab"] {
        color: var(--muted);
        font-weight: 600;
    }

    .stTabs [aria-selected="true"] {
        color: var(--accent) !important;
    }

    .stTabs [data-baseweb="tab-highlight"] {
        background-color: var(--accent);
    }

    /* Sentiment badges */

    .result-label {
        display: inline-flex;
        align-items: center;
        gap: .5rem;
        border-radius: 999px;
        padding: .55rem 1rem;
        margin: .25rem 0 1rem;
        font-size: .9rem;
        font-weight: 700;
    }

    .positive {
        color: var(--positive);
        background: rgba(75, 214, 163, .11);
        border: 1px solid rgba(75, 214, 163, .3);
    }

    .neutral {
        color: var(--neutral);
        background: rgba(169, 181, 189, .1);
        border: 1px solid rgba(169, 181, 189, .25);
    }

    .negative {
        color: var(--negative);
        background: rgba(255, 119, 119, .1);
        border: 1px solid rgba(255, 119, 119, .3);
    }

    /* Score bars */

    div[data-testid="stProgress"] > div {
        background: #263a32;
        border-radius: 99px;
    }

    div[data-testid="stProgress"] > div > div {
        background: var(--accent);
        border-radius: 99px;
    }

    /* Dataframe */

    div[data-testid="stDataFrame"] {
        border: 1px solid var(--border);
        border-radius: 12px;
        overflow: hidden;
    }

    /* Footer */

    .footer {
        border-top: 1px solid var(--border);
        margin-top: 3.5rem;
        padding-top: 1.3rem;
        color: var(--muted);
        font-size: .8rem;
        text-align: center;
    }

    .footer span {
        color: var(--accent);
    }

    /* Alerts */

    div[data-testid="stAlert"] {
        border-radius: 12px;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# ANALYZER
# --------------------------------------------------

analyzer = SentimentIntensityAnalyzer()


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    """
    <div class="topbar">
        <div class="brand">
            <div class="brand-icon">V</div>
            VADER <span style="color:#4bd6a3;">STUDIO</span>
        </div>
        <div class="status">● ANALYSIS ENGINE READY</div>
    </div>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

st.markdown(
    """
    <div class="hero-kicker">NLP · SENTIMENT INTELLIGENCE</div>
    <div class="hero-title">
        Understand the tone<br>
        behind <span>every word.</span>
    </div>
    <div class="hero-copy">
        Transform raw text into meaningful sentiment insights.
        Analyze individual messages or entire batches with
        VADER's rule-based sentiment engine.
    </div>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# SENTIMENT FUNCTIONS
# --------------------------------------------------

def sentiment_name(compound):
    if compound >= 0.05:
        return "Positive", "positive", "😊"

    if compound <= -0.05:
        return "Negative", "negative", "🙁"

    return "Neutral", "neutral", "😐"


def show_scores(scores):
    compound = scores["compound"]

    label, style, icon = sentiment_name(compound)

    st.markdown(
        f'<div class="result-label {style}">{icon} &nbsp; {label} SENTIMENT</div>',
        unsafe_allow_html=True,
    )

    st.metric(
        "Compound score",
        f"{compound:+.4f}",
        help="Overall sentiment score from -1 (most negative) to +1 (most positive).",
    )

    st.progress(
        (compound + 1) / 2,
        text="Sentiment polarity",
    )

    st.markdown("#### Detailed score breakdown")

    score_columns = st.columns(3)

    score_details = [
        ("pos", "Positive", "🟢"),
        ("neu", "Neutral", "⚪"),
        ("neg", "Negative", "🔴"),
    ]

    for column, (key, title, icon) in zip(score_columns, score_details):
        with column:
            column.metric(
                title,
                f"{scores[key] * 100:.1f}%",
            )
            column.progress(scores[key])


# --------------------------------------------------
# ANALYSIS TABS
# --------------------------------------------------

single_tab, batch_tab = st.tabs(
    ["✍️  Single Analysis", "📊  Batch Analysis"]
)


# --------------------------------------------------
# SINGLE TEXT ANALYSIS
# --------------------------------------------------

with single_tab:

    st.markdown(
        """
        <div class="section-heading">Analyze individual text</div>
        <div class="section-caption">
            Enter a sentence, review, comment, or message to detect its sentiment.
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("single_analysis"):

        text = st.text_area(
            "Input text",
            placeholder="Example: I absolutely love this product! The experience was amazing.",
            height=150,
        )

        analyze_single = st.form_submit_button(
            "✦  Analyze sentiment",
            type="primary",
            use_container_width=True,
        )

    if analyze_single:

        if not text.strip():
            st.warning("Please enter some text before analyzing.")

        else:
            st.session_state["single_text"] = text.strip()
            st.session_state["single_scores"] = analyzer.polarity_scores(
                text.strip()
            )

    if "single_scores" in st.session_state:

        st.markdown("### Analysis results")

        with st.container(border=True):

            st.caption("ANALYZED TEXT")

            st.write(st.session_state["single_text"])

            st.divider()

            show_scores(st.session_state["single_scores"])


# --------------------------------------------------
# BATCH TEXT ANALYSIS
# --------------------------------------------------

with batch_tab:

    st.markdown(
        """
        <div class="section-heading">Analyze multiple texts</div>
        <div class="section-caption">
            Paste multiple sentences. Each non-empty line is analyzed separately.
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("batch_analysis"):

        batch_text = st.text_area(
            "Batch input",
            placeholder=(
                "The delivery was fast and the product is great.\\n"
                "I expected more; the quality is disappointing.\\n"
                "The service was okay."
            ),
            height=190,
            label_visibility="collapsed",
        )

        analyze_batch = st.form_submit_button(
            "✦  Analyze batch",
            type="primary",
            use_container_width=True,
        )

    if analyze_batch:

        lines = [
            line.strip()
            for line in batch_text.splitlines()
            if line.strip()
        ]

        if not lines:
            st.warning("Please add at least one non-empty line.")

        else:

            st.session_state["batch_results"] = [
                {
                    "Text": line,
                    **analyzer.polarity_scores(line),
                }
                for line in lines
            ]

    if "batch_results" in st.session_state:

        results = st.session_state["batch_results"]

        average = sum(
            row["compound"] for row in results
        ) / len(results)

        positive = sum(
            row["compound"] >= 0.05 for row in results
        )

        negative = sum(
            row["compound"] <= -0.05 for row in results
        )

        neutral = len(results) - positive - negative

        st.markdown("### Batch overview")

        with st.container(border=True):

            metric_columns = st.columns(4)

            metric_columns[0].metric(
                "Total analyzed",
                len(results),
            )

            metric_columns[1].metric(
                "Positive",
                positive,
            )

            metric_columns[2].metric(
                "Neutral",
                neutral,
            )

            metric_columns[3].metric(
                "Negative",
                negative,
            )

            st.divider()

            st.markdown("#### Average sentiment")

            st.metric(
                "Average compound score",
                f"{average:+.4f}",
            )

            st.progress(
                (average + 1) / 2,
                text="Average sentiment polarity",
            )

            st.divider()

            st.markdown("#### Sentiment distribution")

            distribution_columns = st.columns(3)

            total = len(results)

            distribution = [
                ("Positive", positive, "positive"),
                ("Neutral", neutral, "neutral"),
                ("Negative", negative, "negative"),
            ]

            for column, (label, count, style) in zip(
                distribution_columns,
                distribution,
            ):

                percentage = count / total * 100

                with column:

                    st.markdown(
                        f"""
                        <div class="result-label {style}">
                            {label}
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

                    st.metric(
                        f"{label} texts",
                        f"{count} ({percentage:.1f}%)",
                    )

            st.divider()

            st.markdown("#### Detailed results")

            st.dataframe(
                results,
                hide_index=True,
                use_container_width=True,
            )

            # CSV EXPORT

            csv_buffer = io.StringIO()

            writer = csv.DictWriter(
                csv_buffer,
                fieldnames=results[0].keys(),
            )

            writer.writeheader()
            writer.writerows(results)

            st.download_button(
                "⬇  Download CSV report",
                data=csv_buffer.getvalue().encode("utf-8-sig"),
                file_name="vader_sentiment_results.csv",
                mime="text/csv",
                use_container_width=True,
            )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown(
    """
    <div class="footer">
        Powered by <span>VADER Sentiment Analysis</span><br>
        Rule-based NLP · Context-aware sentiment estimates
    </div>
    """,
    unsafe_allow_html=True,
)