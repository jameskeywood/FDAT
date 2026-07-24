def get_analyst_consensus_score(strong_buy: int,
                            buy: int,
                            hold: int,
                            sell: int,
                            strong_sell: int) -> float:

    total = strong_buy + buy + hold + sell + strong_sell

    if total == 0:
        return 0.0

    score = (
        (5 * strong_buy) +
        (4 * buy) +
        (3 * hold) +
        (2 * sell) +
        (1 * strong_sell)
    ) / total

    return score
