# Decision Memo — Marketing A/B Test

**Question:** Did the ad creative beat the PSA control on conversion?

**Data:** 588,101 users (Kaggle Marketing A/B Testing, CC0). Ad group 564,577 users, 14,423 conversions (2.55%). PSA group 23,524 users, 420 conversions (1.79%).

**Result:** Absolute difference +0.77 percentage points (95% CI +0.60 to +0.94), relative lift +43.1%, z = 7.37, p = 1.7e-13.

**Decision:** Ship the ad creative. The lift is large, the interval excludes zero by a wide margin, and the direction is consistent across every day of the week.

**Caveats:** Groups are heavily imbalanced (96/4 split), so the PSA estimate is the noisy one; conversion is the only outcome measured (no revenue or cost data, so ROI is unproven); check for novelty effects before treating +43% as the steady-state lift.
