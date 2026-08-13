# Support Ticket Auto-Categorization

Reads a support ticket (subject + body) and predicts one of four categories:
Billing, Technical, HR, General. Also returns a confidence score, flags
low-confidence predictions for manual review instead of auto-assigning them,
and tags urgent tickets with a separate keyword rule.

No dataset was attached to the assignment, so `generate_dataset.py`
synthesizes one (~220 tickets, roughly balanced across the 4 categories).
It includes a batch of deliberately ambiguous tickets so the categories
aren't trivially separable, see the comment at the top of that file.

## Files

| File | What it is |
|---|---|
| `data/tickets.csv` | the labeled training data |
| `generate_dataset.py` | builds `data/tickets.csv` |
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

With more data I'd want real (or at least less template generated) tickets,
since the current synthetic set is fairly cleanly separable per category and
the near-perfect test accuracy in the notebook is partly a reflection of
that, not just the model. I'd also want historical outcomes on past
auto-assignments to tune the 60% threshold from evidence instead of a guess,
possibly with a different threshold per category since Billing and Technical
seem to be the pair that actually gets confused. With more time I'd try basic
typo correction and lemmatization on the input, and compare TF-IDF against a
small sentence-embedding model, which should generalize better to unfamiliar
phrasing than pure keyword overlap.
