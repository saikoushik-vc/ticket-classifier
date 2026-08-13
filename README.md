# Support Ticket Auto-Categorization

Reads a support ticket (subject + body) and predicts one of four categories:
Billing, Technical, HR, General. Returns a confidence score, flags
low-confidence predictions for manual review instead of auto-assigning them,
and tags urgent tickets separately.

## How this was built

No dataset came with the assignment, so the training data (`data/tickets.csv`)
was synthesized with AI assistance and then reviewed by me for balance and
realism before use, see `generate_dataset.py` for how it's assembled.

From there I built this in two passes:

**v1, `raw_v1.py`** - a rough first pass I wrote and ran myself, step by
step: load data, basic cleaning, TF-IDF, Naive Bayes, predictions on 5 new
tickets. Got 97.7% test accuracy and correctly predicted 4 of 5 new tickets
(missed a "student discounts" ticket, predicted HR instead of General).
The comment block at the bottom of that file lists what I knew was missing
(short stopword list, no bigrams, no confidence score, only tried one model).

**Enhanced version** - addresses those gaps: Logistic Regression compared
against Naive Bayes rather than assumed, bigrams added to TF-IDF, a 60%
confidence threshold that routes uncertain predictions to manual review
instead of guessing, a keyword-based urgency tag, and a Streamlit demo so it
works as an actual on-demand tool instead of a static script. This is the
version described in the rest of this README and in `ticket_classifier.ipynb`.

### Screenshots

`raw_v1.py` output, the rough first pass, 97.7% test accuracy, 4 of 5 new
tickets correct:

![raw v1 terminal output](screenshots/raw_v1_output.png)

Streamlit demo, high confidence, auto-assigned: a clear-cut billing
complaint scores 61.9% and gets classified directly, no review needed.

![streamlit high confidence](screenshots/streamlit_high_confidence.png)

Streamlit demo, low confidence, flagged for review: a vague ticket with no
real category signal scores 28.7% across the board, and instead of guessing,
the system routes it to manual review. This is the threshold from section 6
of the notebook working as intended.

![streamlit low confidence](screenshots/streamlit_low_confidence.png)

## Files

| File | What it is |
|---|---|
| `data/tickets.csv` | the labeled training data |
| `generate_dataset.py` | builds `data/tickets.csv` |
| `raw_v1.py` | the rough first pass, kept as-is to show the starting point |
| `ticket_classifier.ipynb` | main notebook: cleaning, TF-IDF, model comparison, evaluation, confidence/review logic, priority tagging, predictions on new tickets, reflection |
| `ticket_utils.py` | shared cleaning + classification logic used by `app.py` and `predict_cli.py` |
| `train.py` | standalone training script, saves `model.pkl` / `vectorizer.pkl` |
| `app.py` | Streamlit live demo |
| `predict_cli.py` | terminal live demo, no streamlit needed |
| `model.pkl`, `vectorizer.pkl` | trained artifacts, already included so the demos work without re-training |

## Setup

```bash
pip install -r requirements.txt
```

## Run

Retrain from scratch (optional, `model.pkl`/`vectorizer.pkl` are already committed):
```bash
python generate_dataset.py   # only if you want to regenerate the data
python train.py
```

Live demo:
```bash
streamlit run app.py
```

or, without streamlit:
```bash
python predict_cli.py
```

Or open `ticket_classifier.ipynb` for the full walkthrough (works in Colab too,
just upload `data/tickets.csv` alongside it first).

## Approach summary

TF-IDF (unigrams + bigrams) into Logistic Regression, picked over Multinomial
Naive Bayes after comparing both on the same held-out split. Predictions
under 60% confidence are routed to a manual review queue instead of being
auto-assigned, since that's what actually catches the model's wrong guesses
on phrasing it hasn't seen before (see section 8 of the notebook for a
concrete example of this happening). Urgency is tagged separately with a
keyword rule rather than folded into the classifier, it's easier to audit and
doesn't need training data.

## Reflection

With more data I'd want real (or at least less template-generated) tickets,
since the current synthetic set is fairly cleanly separable per category and
the near-perfect test accuracy in the notebook is partly a reflection of
that, not just the model. I'd also want historical outcomes on past
auto-assignments to tune the 60% threshold from evidence instead of a guess,
possibly with a different threshold per category since Billing and Technical
seem to be the pair that actually gets confused. With more time I'd try basic
typo correction and lemmatization on the input, and compare TF-IDF against a
small sentence-embedding model, which should generalize better to unfamiliar
phrasing than pure keyword overlap.