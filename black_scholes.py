import numpy as np
from scipy.stats import norm


def _d1_d2(S0: float, K: float, r: float, sigma: float, T: float) -> tuple[float, float]:
    d1 = (np.log(S0 / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return d1, d2


def black_scholes_call(S0: float, K: float, r: float, sigma: float, T: float) -> float:
    """
    Black–Scholes price of a European call option.
    """
    d1, d2 = _d1_d2(S0, K, r, sigma, T)
    call_price = S0 * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    return float(call_price)


def black_scholes_put(S0: float, K: float, r: float, sigma: float, T: float) -> float:
    """
    Black–Scholes price of a European put option.
    """
    d1, d2 = _d1_d2(S0, K, r, sigma, T)
    put_price = K * np.exp(-r * T) * norm.cdf(-d2) - S0 * norm.cdf(-d1)
    return float(put_price)
