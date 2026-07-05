"""
Logarithmic Market Scoring Rule (Hanson 2003).

Skeleton implementation. You will fill this in during Week 1 Sat/Sun.

The cost function for an n-outcome market with quantity vector q and
liquidity parameter b is:

    C(q) = b * ln( sum_i exp(q_i / b) )

Prices are the partial derivatives:

    p_i(q) = exp(q_i / b) / sum_j exp(q_j / b)

Note that prices always sum to 1 (probabilities).

The cost of a trade from q to q' is C(q') - C(q).

Maximum loss for the market maker is bounded by b * ln(n).
"""

import numpy as np


class LMSR:
    def __init__(self, n_outcomes: int, b: float):
        """
        Args:
            n_outcomes: number of mutually exclusive outcomes (>=2)
            b: liquidity parameter (>0). Larger b => less price sensitivity
               and more subsidy required.
        """
        if n_outcomes < 2:
            raise ValueError("Need at least 2 outcomes")
        if b <= 0:
            raise ValueError("Liquidity parameter b must be positive")

        self.n = n_outcomes
        self.b = float(b)
        self.q = np.zeros(n_outcomes, dtype=float)

    def cost(self, q: np.ndarray) -> float:
        """C(q) = b * ln(sum(exp(q_i / b)))."""
        # TODO Week 1: implement.
        raise NotImplementedError("Implement C(q) in Week 1 Saturday session")

    def prices(self, q: np.ndarray | None = None) -> np.ndarray:
        """Softmax of q/b."""
        # TODO Week 1: implement.
        raise NotImplementedError("Implement prices in Week 1 Saturday session")

    def trade_cost(self, delta: np.ndarray) -> float:
        """Cost of moving from current q to q + delta."""
        # TODO Week 1: implement.
        raise NotImplementedError("Implement trade cost")

    def execute_trade(self, delta: np.ndarray) -> float:
        """Apply trade, return its cost."""
        # TODO Week 1: implement.
        raise NotImplementedError("Implement execute trade")

    def max_loss(self) -> float:
        """Bounded market-maker loss: b * ln(n)."""
        return self.b * np.log(self.n)


if __name__ == "__main__":
    # Once implemented, this should print something reasonable.
    m = LMSR(n_outcomes=2, b=100)
    print(f"Max loss bound for 2-outcome, b=100: {m.max_loss():.4f}")
    print("Implement cost() and prices() and re-run.")
