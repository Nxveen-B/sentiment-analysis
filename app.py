import csv
import io

import streamlit as st

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


st.set_page_config(
    page_title="VADER Sentiment Studio",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(ellipse at 12% 0%, rgba(32, 155, 133, .12), transparent 34rem),
            #f5f7f8;
    }
    .block-container { max-width: 1050px; padding-top: 2.7rem; }
    .hero-kicker {
        color: #167c69; font-size: .78rem; font-weight: 750;
        letter-spacing: .14em; text-transform: uppercase;
    }
    .hero-title {
        color: #172a2a; font-size: clamp(2.2rem, 5vw, 3.4rem);
        font-weight: 760; letter-spacing: -.055em; line-height: 1.08;
        margin: .35rem 0 .65rem;
    }
    .hero-copy { color: #607071; font-size: 1.04rem; margin-bottom: 1.5rem; }
    div[data-testid="stForm"], div[data-testid="stVerticalBlockBorderWrapper"] {
        border-color: #e2e9e8;
        border-radius: 18px;
    }
    .result-label {
        border-radius: 999px; display: inline-block; font-weight: 700;
        padding: .38rem .8rem; margin: .2rem 0 .8rem;
    }
    .positive { background: #e1f4ec; color: #176b4c; }
    .neutral { background: #edf0f1; color: #526165; }
    .negative { background: #fbe8e6; color: #a13d35; }
    .footnote { color: #788687; font-size: .85rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

analyzer = SentimentIntensityAnalyzer()

st.markdown('<div class="hero-kicker">VADER · Sentiment analysis</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-title">Understand the tone<br>behind your text.</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-copy">Analyze a sentence or a whole batch. '
    'Scores are calculated locally with VADER.</div>',
    unsafe_allow_html=True,
)

single_tab, batch_tab = st.tabs(["✍️  Single text", "📚  Batch analysis"])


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
        '<div class="result-label ' + style + '">' + icon + " &nbsp;" + label + "</div>",
        unsafe_allow_html=True,
    )
    st.metric("Compound score", f"{compound:+.4f}", help="Overall sentiment, from -1 (most negative) to +1 (most positive).")
    st.progress((compound + 1) / 2, text="Overall sentiment")
    score_columns = st.columns(3)
    for column, key, title in zip(
        score_columns,
        ("pos", "neu", "neg"),
        ("Positive", "Neutral", "Negative"),
    ):
        column.metric(title, f"{scores[key] * 100:.1f}%")
        column.progress(scores[key])


with single_tab:
    with st.form("single_analysis"):
        text = st.text_area(
            "Text to analyze",
            placeholder="Try: I absolutely love this — it made my day!",
            height=150,
            help="VADER works especially well on short, informal English text.",
        )
        analyze_single = st.form_submit_button("Analyze sentiment", type="primary", use_container_width=True)

    if analyze_single:
        if not text.strip():
            st.warning("Enter some text first.")
        else:
            st.session_state["single_text"] = text.strip()
            st.session_state["single_scores"] = analyzer.polarity_scores(text.strip())

    if "single_scores" in st.session_state:
        with st.container(border=True):
            st.subheader("Analysis")
            st.caption(st.session_state["single_text"])
            show_scores(st.session_state["single_scores"])

with batch_tab:
    st.write("Paste one text per line. Blank lines are ignored.")
    with st.form("batch_analysis"):
        batch_text = st.text_area(
            "Texts to analyze",
            placeholder="The delivery was fast and the product is great.\nI expected more; the quality is disappointing.",
            height=190,
            label_visibility="collapsed",
        )
        analyze_batch = st.form_submit_button("Analyze batch", type="primary", use_container_width=True)

    if analyze_batch:
        lines = [line.strip() for line in batch_text.splitlines() if line.strip()]
        if not lines:
            st.warning("Add at least one non-empty line to analyze.")
        else:
            st.session_state["batch_results"] = [
                {"Text": line, **analyzer.polarity_scores(line)} for line in lines
            ]

    if "batch_results" in st.session_state:
        results = st.session_state["batch_results"]
        average = sum(row["compound"] for row in results) / len(results)
        positive = sum(row["compound"] >= 0.05 for row in results)
        negative = sum(row["compound"] <= -0.05 for row in results)
        neutral = len(results) - positive - negative

        with st.container(border=True):
            st.subheader("Batch results")
            metric_columns = st.columns(4)
            metric_columns[0].metric("Texts analyzed", len(results))
            metric_columns[1].metric("Positive", positive)
            metric_columns[2].metric("Neutral", neutral)
            metric_columns[3].metric("Negative", negative)
            st.caption(f"Average compound score: {average:+.4f}")
            st.dataframe(results, hide_index=True)

            csv_buffer = io.StringIO()
            writer = csv.DictWriter(csv_buffer, fieldnames=results[0].keys())
            writer.writeheader()
            writer.writerows(results)
            st.download_button(
                "Download results as CSV",
                data=csv_buffer.getvalue().encode("utf-8-sig"),
                file_name="vader_sentiment_results.csv",
                mime="text/csv",
            )

st.markdown(
    '<p class="footnote">VADER provides rule-based sentiment estimates; interpret scores in context.</p>',
    unsafe_allow_html=True,
)
