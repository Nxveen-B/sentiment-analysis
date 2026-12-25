# VADER Sentiment Analysis

A Streamlit application for analyzing the sentiment of English text with VADER (Valence Aware Dictionary and sEntiment Reasoner). The app supports individual text analysis and batch analysis, with downloadable CSV results.

## Project Overview

This project demonstrates practical rule-based sentiment analysis in a simple web interface. Users can:

- Analyze one sentence or paragraph.
- Analyze multiple lines of text in a batch.
- View positive, neutral, and negative proportions.
- View an overall compound score.
- Download batch results as a CSV file.

The application uses the local VADER implementation included in this repository. It does not send analyzed text to an external sentiment-analysis API.

## Problem Statement

Unstructured text can contain subjective opinions that are difficult to summarize manually. The goal of this project is to provide a fast, interpretable estimate of whether a piece of text expresses positive, neutral, or negative sentiment.

This project is intended for short, informal text such as reviews, comments, and social-media-style messages. VADER is not a general measure of truth, intent, emotion, or the presence of sensitive topics.

## Sentiment Analysis Methodology

VADER combines a sentiment lexicon with a set of rules for contextual modifiers. It considers factors such as:

- Positive and negative words in the lexicon.
- Negation, for example "not happy."
- Booster words, for example "very" or "really."
- Punctuation, such as exclamation marks.
- Capitalization, such as "LOVE."
- Common emoticons and emojis.
- Contrastive conjunctions, such as "but."

For a text input, VADER calculates three normalized scores:

- `pos`: proportion of the text associated with positive sentiment.
- `neu`: proportion of the text associated with neutral sentiment.
- `neg`: proportion of the text associated with negative sentiment.

The three proportions sum to approximately `1.0`. VADER also calculates a normalized compound score that summarizes the overall sentiment.

## VADER Implementation

The app imports the bundled analyzer in `app.py`:

```python
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()
scores = analyzer.polarity_scores(text)
```

`polarity_scores()` returns a dictionary containing `pos`, `neu`, `neg`, and `compound`. Batch analysis applies the same function to every non-empty line.

```python
results = [
    {"Text": line, **analyzer.polarity_scores(line)}
    for line in lines
]
```

## Compound Score Interpretation

The compound score is normalized to the range `-1.0` to `+1.0`:

| Compound score | Classification |
| --- | --- |
| `>= 0.05` | Positive |
| `> -0.05` and `< 0.05` | Neutral |
| `<= -0.05` | Negative |

Examples:

- `+1.0`: strongly positive
- `0.0`: neutral or balanced
- `-1.0`: strongly negative

The thresholds used here follow VADER's commonly used compound-score classification conventions. They are estimates and should be interpreted according to the application domain.

## Installation

### Prerequisites

- Python 3.9 or newer
- `pip`

### Steps

1. Clone the repository:

```bash
git clone <repository-url>
cd vadersentiment
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Start the Streamlit app:

```bash
streamlit run app.py
```

5. Open the local URL shown in the terminal, usually `http://localhost:8501`.

## Example Inputs and Outputs

### Single Text

**Input**

> I absolutely love this — it made my day!

**Example output**

```text
Positive
Compound: 0.6989
Positive: 37.4%
Neutral: 62.6%
Negative: 0.0%
```

### Batch Text

**Input**

```text
The delivery was fast and the product is great.
I expected more; the quality is disappointing.
The package arrived at 3 PM.
```

**Example output**

| Text | pos | neu | neg | compound | Sentiment |
| --- | ---: | ---: | ---: | ---: | --- |
| The delivery was fast and the product is great. | 0.339 | 0.661 | 0.000 | 0.6249 | Positive |
| I expected more; the quality is disappointing. | 0.000 | 0.652 | 0.348 | -0.4939 | Negative |
| The package arrived at 3 PM. | 0.000 | 1.000 | 0.000 | 0.0000 | Neutral |

The batch view also reports the number of positive, neutral, and negative texts, the average compound score, and a CSV download.

## Screenshots

Add interface and result images to a `screenshots/` directory and reference them here.

### Application interface

```text
screenshots/interface.png
```

### Analysis results

```text
screenshots/results.png
```

For example:

```markdown
![Application interface](screenshots/interface.png)
![Analysis results](screenshots/results.png)
```

## Project Structure

```text
vadersentiment/
├── app.py                         # Streamlit application
├── requirements.txt               # Runtime dependencies
├── README.md                      # Project documentation
├── LICENSE.txt                    # MIT license
├── vaderSentiment/
│   ├── vaderSentiment.py          # VADER analyzer implementation
│   ├── vader_lexicon.txt          # Sentiment lexicon
│   └── emoji_utf8_lexicon.txt     # Emoji sentiment lexicon
├── additional_resources/          # Lexicon-building resources
├── setup.py                       # Python package configuration
└── setup.cfg
```

## Limitations

- VADER is primarily designed for English text.
- Sarcasm, irony, ambiguity, and domain-specific language can be misclassified.
- It may overlook context that requires human or document-level understanding.
- A positive or negative label does not necessarily represent the author's true intent.
- VADER is a lexicon and rule-based model, not a large language model or a context-trained classifier.
- Social-media or review slang may require lexicon updates or domain adaptation.

## Future Improvements

- Add support for CSV and text-file uploads.
- Add multilingual sentiment analysis.
- Add historical analysis and result visualization.
- Allow users to customize classification thresholds.
- Add model comparison with a machine-learning or transformer-based approach.
- Improve accessibility and mobile styling.
- Add automated tests and CI checks.
- Provide more detailed explanations for why each text received its score.

## Credits and References

- C.J. Hutto and Eric Gilbert, "VADER: A Parsimonious Rule-based Model for Sentiment Analysis of Social Media Text," ICWSM 2014.
- VADER Python repository: <https://github.com/cjhutto/vaderSentiment>
- Streamlit: <https://streamlit.io/>

## License

This project is distributed under the MIT License. See [LICENSE.txt](LICENSE.txt) for details.
