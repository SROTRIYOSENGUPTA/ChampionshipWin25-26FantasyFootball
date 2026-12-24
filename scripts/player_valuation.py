#!/usr/bin/env python3
"""
Bayesian Player Valuation Model

Builds posterior distributions over player projections by integrating:
1. Prior: Historical player-type baselines (position, age, role)
2. Likelihood: 2024 performance + team/coaching changes
3. Posterior: Updated player projection post-integration
"""

import numpy as np
import pandas as pd
from scipy import stats
import json

class BayesianPlayerValuation:
    def __init__(self, prior_means=None, prior_stds=None):
        """
        Initialize Bayesian player valuation model.

        Args:
            prior_means: Dict of position -> mean FPTS baseline
            prior_stds: Dict of position -> std FPTS baseline
        """
        # Historical baselines by position
        self.prior_means = prior_means or {
            'QB': 240.0,
            'RB': 220.0,
            'WR': 200.0,
            'TE': 140.0,
            'K': 150.0,
            'DEF': 120.0
        }

        self.prior_stds = prior_stds or {
            'QB': 60.0,
            'RB': 70.0,
            'WR': 65.0,
            'TE': 50.0,
            'K': 40.0,
            'DEF': 45.0
        }

    def compute_posterior(self, player_data):
        """
        Compute posterior distribution for a player.

        Args:
            player_data: Dict with 'position', 'prior_mean', 'observed_fpts', 'observed_std'

        Returns:
            Dict with posterior mean, std, and confidence interval
        """
        position = player_data['position']

        # Prior (baseline)
        prior_mean = self.prior_means.get(position, 150.0)
        prior_std = self.prior_stds.get(position, 50.0)
        prior_precision = 1.0 / (prior_std ** 2)

        # Likelihood (observed data from 2024)
        obs_mean = player_data.get('observed_fpts', prior_mean)
        obs_std = player_data.get('observed_std', prior_std * 0.8)  # Reduce by 20%
        obs_precision = 1.0 / (obs_std ** 2)

        # Posterior (Bayesian update)
        posterior_precision = prior_precision + obs_precision
        posterior_mean = (prior_precision * prior_mean + obs_precision * obs_mean) / posterior_precision
        posterior_std = np.sqrt(1.0 / posterior_precision)

        # Confidence intervals
        ci_95_lower = posterior_mean - 1.96 * posterior_std
        ci_95_upper = posterior_mean + 1.96 * posterior_std

        return {
            'player': player_data.get('name', 'Unknown'),
            'position': position,
            'posterior_mean': round(posterior_mean, 2),
            'posterior_std': round(posterior_std, 2),
            'ci_95_lower': round(ci_95_lower, 2),
            'ci_95_upper': round(ci_95_upper, 2),
            'observed_fpts': obs_mean,
            'prior_mean': prior_mean
        }

    def identify_mispricings(self, players_df, adp_df):
        """
        Compare Bayesian projections vs. ADP consensus to find mispricings.

        Args:
            players_df: DataFrame with player projections
            adp_df: DataFrame with Average Draft Position data

        Returns:
            DataFrame with mispricings ranked by opportunity
        """
        mispricings = []

        for idx, player in players_df.iterrows():
            adp_pick = adp_df.get(player['name'], 100)
            our_projection = player['posterior_mean']

            # Value = how many rounds we can get the player cheaper
            value = adp_pick - (player['draft_round_expected'] or 100)

            if value > 0:  # We can get player cheaper than consensus
                mispricings.append({
                    'player': player['name'],
                    'position': player['position'],
                    'our_projection': round(our_projection, 2),
                    'adp_round': adp_pick,
                    'value_rounds': value,
                    'confidence': 'HIGH' if player['posterior_std'] < 20 else 'MEDIUM'
                })

        return pd.DataFrame(mispricings).sort_values('value_rounds', ascending=False)


def main():
    """Example: Bayesian valuation for 2025 championship roster."""

    model = BayesianPlayerValuation()

    # 2025 roster data with observed FPTS
    roster = [
        {
            'name': 'Josh Allen',
            'position': 'QB',
            'observed_fpts': 364.62,
            'observed_std': 15.0,
            'team': 'BUF',
            'notes': 'Elite QB, full health in 2025'
        },
        {
            'name': 'CeeDee Lamb',
            'position': 'WR',
            'observed_fpts': 200.9,
            'observed_std': 18.0,
            'team': 'DAL',
            'notes': 'Established WR, good volume'
        },
        {
            'name': 'James Cook III',
            'position': 'RB',
            'observed_fpts': 302.2,
            'observed_std': 16.0,
            'team': 'BUF',
            'notes': 'Elite RB, high carry volume'
        },
        {
            'name': 'George Pickens',
            'position': 'WR',
            'observed_fpts': 291.9,
            'observed_std': 20.0,
            'team': 'DAL',
            'notes': 'Emerging talent, expanding role'
        },
        {
            'name': 'Ka\'imi Fairbairn',
            'position': 'K',
            'observed_fpts': 190.0,
            'observed_std': 8.0,
            'team': 'HOU',
            'notes': '99.1% FG accuracy'
        }
    ]

    print("=" * 70)
    print("BAYESIAN PLAYER VALUATION - 2025 CHAMPIONSHIP ROSTER")
    print("=" * 70)
    print()

    posteriors = []
    for player_data in roster:
        posterior = model.compute_posterior(player_data)
        posteriors.append(posterior)

        print(f"Player: {posterior['player']} ({posterior['position']})")
        print(f"  Posterior Mean: {posterior['posterior_mean']} FPTS")
        print(f"  Posterior Std:  {posterior['posterior_std']}")
        print(f"  95% CI: [{posterior['ci_95_lower']}, {posterior['ci_95_upper']}]")
        print(f"  Confidence: {'HIGH' if posterior['posterior_std'] < 20 else 'MEDIUM'}")
        print()

    print("=" * 70)
    print("POSTERIOR SUMMARY TABLE")
    print("=" * 70)
    df_posteriors = pd.DataFrame(posteriors)
    print(df_posteriors.to_string(index=False))
    print()


if __name__ == '__main__':
    main()
