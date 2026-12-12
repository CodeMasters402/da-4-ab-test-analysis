import math
from src.analysis import two_proportion_ztest, required_sample_size, achieved_power

def test_ztest_known():
    r = two_proportion_ztest(100, 1000, 50, 1000)
    assert abs(r["p1"] - 0.10) < 1e-9 and abs(r["diff"] - 0.05) < 1e-9
    assert r["p_value"] < 0.001 and r["ci_low"] > 0

def test_no_difference():
    r = two_proportion_ztest(50, 1000, 50, 1000)
    assert abs(r["z"]) < 1e-9 and r["p_value"] > 0.99

def test_sample_size_monotonic():
    assert required_sample_size(0.02, 0.002) > required_sample_size(0.02, 0.005)

def test_power_increases_with_n():
    assert achieved_power(0.02, 0.003, 50000) > achieved_power(0.02, 0.003, 5000)
