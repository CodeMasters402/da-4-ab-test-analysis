Did the ad actually win — or was it noise? I ran the numbers properly.

DA-4 of my 15-project portfolio: a marketing A/B test analysis on 588,101 users (Kaggle Marketing A/B Testing dataset). Ad group converted at 2.55% vs 1.79% for the PSA control — a +43.1% relative lift, +0.77 percentage points (95% CI +0.60 to +0.94), z = 7.37, p = 1.7e-13.

Instead of stopping at "significant", I built the full decision package: a two-proportion z-test in scipy, power analysis, a sample-size calculator (how many users per group to detect a given effect at 80% power), a Streamlit report app, and a written decision memo — ship the creative, with the caveats stated plainly (96/4 group imbalance, no revenue data, so ROI is still unproven).

Tests: 4/4 passing. The lesson I keep relearning: the statistic is the easy part — the decision, and its limits, are the deliverable.

#DataAnalysis #ABTesting #Python #Statistics #BuildInPublic
