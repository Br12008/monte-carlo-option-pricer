import numpy as np


def simulate_terminal_prices(
    S0: float,
    r: float,
    sigma: float,
    T: float,
    n_sims: int,
    seed: int | None = None,
) -> np.ndarray:
    """
    Simulate terminal stock prices S_T under geometric Brownian motion (GBM)
    using the risk-neutral measure.

    dS_t = r S_t dt + sigma S_t dW_t
    """
    if seed is not None:
        np.random.seed(seed)

    # Standard normal draws
    Z = np.random.normal(0.0, 1.0, n_sims)

    # Closed-form GBM solution
    drift = (r - 0.5 * sigma**2) * T
    diffusion = sigma * np.sqrt(T) * Z
    ST = S0 * np.exp(drift + diffusion)

    return ST


def price_european_option_mc(
    S0: float,
    K: float,
    r: float,
    sigma: float,
    T: float,
    n_sims: int = 100_000,
    option_type: str = "call",
    seed: int | None = None,
) -> float:
    """
    Monte Carlo price for a European call or put option.

    Parameters
    ----------
    S0 : float
        Initial stock price
    K : float
        Strike price
    r : float
        Risk-free interest rate (annual, continuously compounded)
    sigma : float
        Volatility (annual)
    T : float
        Time to maturity in years
    n_sims : int
        Number of Monte Carlo simulations
    option_type : str
        "call" or "put"
    seed : int | None
        Random seed for reproducibility

    Returns
    -------
    float
        Estimated option price
    """
    ST = simulate_terminal_prices(S0, r, sigma, T, n_sims, seed)

    option_type = option_type.lower()
    if option_type == "call":
        payoff = np.maximum(ST - K, 0.0)
    elif option_type == "put":
        payoff = np.maximum(K - ST, 0.0)
    else:
        raise ValueError("option_type must be 'call' or 'put'")

    discounted_payoff = np.exp(-r * T) * payoff
    return float(discounted_payoff.mean())


class MonteCarloPricer:
    """
    Object-oriented wrapper around the Monte Carlo pricer.
    Makes the project look more like a 'pricing engine'.
    """

    def __init__(
        self,
        S0: float,
        K: float,
        r: float,
        sigma: float,
        T: float,
        n_sims: int = 100_000,
        seed: int | None = None,
    ):
        self.S0 = S0
        self.K = K
        self.r = r
        self.sigma = sigma
        self.T = T
        self.n_sims = n_sims
        self.seed = seed

    def _simulate_ST(self) -> np.ndarray:
        return simulate_terminal_prices(
            self.S0, self.r, self.sigma, self.T, self.n_sims, self.seed
        )

    def price(self, option_type: str = "call") -> float:
        ST = self._simulate_ST()

        option_type = option_type.lower()
        if option_type == "call":
            payoff = np.maximum(ST - self.K, 0.0)
        elif option_type == "put":
            payoff = np.maximum(self.K - ST, 0.0)
        else:
            raise ValueError("option_type must be 'call' or 'put'")

        discounted_payoff = np.exp(-self.r * self.T) * payoff
        return float(discounted_payoff.mean())
