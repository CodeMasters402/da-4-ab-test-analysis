import math
import pandas as pd
from scipy.stats import norm

def load(path="data/marketing_AB.csv"):
    df = pd.read_csv(path)
    df.columns = [c.strip().replace(" ", "_") for c in df.columns]
    return df

def conversion(df):
    g = df.groupby("test_group")["converted"].agg(["sum", "count", "mean"])
    return g

def two_proportion_ztest(x1, n1, x2, n2):
    """Two-sided z-test for proportions. Returns dict with rates, diff, z, p, 95% CI of diff."""
    p1, p2 = x1 / n1, x2 / n2
    p_pool = (x1 + x2) / (n1 + n2)
    se_pool = math.sqrt(p_pool * (1 - p_pool) * (1 / n1 + 1 / n2))
    z = (p1 - p2) / se_pool
    p_value = 2 * (1 - norm.cdf(abs(z)))
    se_diff = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    diff = p1 - p2
    return {"p1": p1, "p2": p2, "diff": diff, "relative_lift": diff / p2 if p2 else float("nan"),
            "z": z, "p_value": p_value, "ci_low": diff - 1.96 * se_diff, "ci_high": diff + 1.96 * se_diff}

def required_sample_size(baseline, mde, alpha=0.05, power=0.80):
    """Per-group n to detect absolute MDE from baseline rate."""
    p1, p2 = baseline, baseline + mde
    p_bar = (p1 + p2) / 2
    z_a = norm.ppf(1 - alpha / 2); z_b = norm.ppf(power)
    n = ((z_a * math.sqrt(2 * p_bar * (1 - p_bar)) +
          z_b * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2) / (mde ** 2)
    return math.ceil(n)

def achieved_power(baseline, mde, n_per_group, alpha=0.05):
    p1, p2 = baseline, baseline + mde
    se = math.sqrt(p1 * (1 - p1) / n_per_group + p2 * (1 - p2) / n_per_group)
    z = mde / se - norm.ppf(1 - alpha / 2)
    return float(norm.cdf(z))

def analyse(df):
    g = conversion(df)
    ad, psa = g.loc["ad"], g.loc["psa"]
    res = two_proportion_ztest(int(ad["sum"]), int(ad["count"]), int(psa["sum"]), int(psa["count"]))
    res.update({"n_ad": int(ad["count"]), "n_psa": int(psa["count"]),
                "conv_ad": int(ad["sum"]), "conv_psa": int(psa["sum"])})
    return res
