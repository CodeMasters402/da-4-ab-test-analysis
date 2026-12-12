# DA-4 Marketing A/B Test Analysis

Did the ad actually win? A proper two-proportion z-test on 588,101 users from the Kaggle Marketing A/B Testing dataset (CC0), with power analysis, a sample-size calculator and a decision memo.

## Key results
- Ad conversion 2.55% (14,423 / 564,577) vs PSA 1.79% (420 / 23,524)
- Difference +0.77pp (95% CI +0.60 to +0.94), relative lift +43.1%, z=7.37, p=1.7e-13
- Decision: ship the ad creative (see reports/decision_memo.md)

## Screenshot

![Conversion by group and by day](assets/dashboard.png)

![Animated version](assets/dashboard.gif)

## Setup
```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/kaggle datasets download -d faviovaz/marketing-ab-testing -p data --unzip
.venv/bin/streamlit run app.py
.venv/bin/pytest -q
```

## What I would improve next
- Sequential testing / peeking correction, revenue-weighted outcome, segment-level heterogeneity with multiple-testing control.
