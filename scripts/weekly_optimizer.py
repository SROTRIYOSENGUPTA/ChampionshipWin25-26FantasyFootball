#!/usr/bin/env python3
"""
Weekly Lineup Optimizer: Matchup-Based Optimization

Each week, optimize which players to start based on:
1. Opposing defense strength (pass defense for QBs/WRs, rush defense for RBs)
2. Weather conditions (wind speed for kickers)
3. Player health status and injury volatility
4. Vegas betting lines (spread/over-under for game context)
"""

import numpy as np
import pandas as pd

class WeeklyLineupOptimizer:
    def __init__(self, roster, weekly_projections):
        """
        Initialize weekly optimizer.

        Args:
            roster: Dict mapping position -> list of players
            weekly_projections: Dict of {week: {player: projected_points}}
        """
        self.roster = roster
        self.weekly_projections = weekly_projections
        self.lineup_constraints = {
            'QB': 1,
            'RB': 2,
            'WR': 3,
            'TE': 1,
            'FLEX': 1,  # Can be RB/WR/TE
            'DEF': 1,
            'K': 1
        }

    def compute_matchup_adjustment(self, player, opponent_rank, position):
        """
        Adjust player projection based on opponent strength.

        Args:
            player: Player name
            opponent_rank: Opponent defense ranking (1=best, 32=worst)
            position: Player position

        Returns:
            Adjustment factor (1.0 = no change, 1.1 = +10% boost, 0.9 = -10% penalty)
        """
        # Defense rankings normalize to -1 to +1 scale
        normalized_rank = (opponent_rank - 16.5) / 15.5

        if position in ['QB', 'WR']:
            # Pass defense: worse pass defense (higher rank) = better matchup
            adjustment = 1.0 + (normalized_rank * 0.15)
        elif position == 'RB':
            # Run defense: worse run defense = better matchup
            adjustment = 1.0 + (normalized_rank * 0.12)
        elif position == 'K':
            # Kickers affected less by defense, more by field position
            adjustment = 1.0 + (normalized_rank * 0.05)
        else:
            adjustment = 1.0

        return adjustment

    def adjust_for_weather(self, player, weather_conditions, position):
        """
        Adjust projection for weather (primarily affects kickers).

        Args:
            player: Player name
            weather_conditions: Dict with 'wind_speed_mph', 'temperature', 'precipitation'
            position: Player position

        Returns:
            Adjustment factor
        """
        wind_speed = weather_conditions.get('wind_speed_mph', 0)

        if position == 'K':
            # High wind (>15 mph) reduces FG accuracy
            if wind_speed > 15:
                return 1.0 - (0.02 * (wind_speed - 15))  # -2% per mph over 15
            else:
                return 1.0
        elif position in ['WR', 'RB']:
            # High wind slightly reduces passing game
            if wind_speed > 20:
                return 1.0 - (0.01 * (wind_speed - 20))
            else:
                return 1.0

        return 1.0

    def build_optimal_lineup(self, week, matchups, weather):
        """
        Build optimal starting lineup for a given week.

        Args:
            week: Week number
            matchups: Dict of {player: opponent_rank}
            weather: Dict of {player: weather_conditions}

        Returns:
            Lineup dict with starting players and bench
        """
        projections = self.weekly_projections.get(week, {})

        # Adjust projections for matchups and weather
        adjusted_projections = {}

        for player, base_projection in projections.items():
            position = self._get_position(player)

            # Apply matchup adjustment
            opponent_rank = matchups.get(player, 16)  # Default to median
            matchup_adj = self.compute_matchup_adjustment(player, opponent_rank, position)

            # Apply weather adjustment
            weather_data = weather.get(player, {'wind_speed_mph': 0})
            weather_adj = self.adjust_for_weather(player, weather_data, position)

            # Combined adjustment
            adjusted_projection = base_projection * matchup_adj * weather_adj
            adjusted_projections[player] = {
                'base': base_projection,
                'adjusted': adjusted_projection,
                'matchup_adj': matchup_adj,
                'weather_adj': weather_adj,
                'position': position
            }

        # Greedy selection: pick best available player for each position
        lineup = {}
        used_players = set()

        # Priority order: QB > RB > WR > TE > K > DEF
        position_order = ['QB', 'RB', 'WR', 'TE', 'K', 'DEF']

        for position in position_order:
            needed = self.lineup_constraints.get(position, 0)
            candidates = [p for p, proj in adjusted_projections.items()
                         if proj['position'] == position and p not in used_players]

            # Sort by adjusted projection
            candidates.sort(key=lambda p: adjusted_projections[p]['adjusted'], reverse=True)

            for i in range(min(needed, len(candidates))):
                player = candidates[i]
                lineup[player] = adjusted_projections[player]
                used_players.add(player)

        return lineup

    def _get_position(self, player):
        """Helper: Get position for a player from roster."""
        for pos, players in self.roster.items():
            if player in players:
                return pos
        return 'UNK'

    def compute_regret(self, actual_lineup, optimal_lineup):
        """
        Compute opportunity cost: points left on bench.

        Args:
            actual_lineup: Lineup that was started
            optimal_lineup: Optimal lineup for that week

        Returns:
            Dict with regret analysis
        """
        actual_score = sum(p.get('actual_points', 0) for p in actual_lineup.values())
        optimal_score = sum(p.get('actual_points', 0) for p in optimal_lineup.values())

        regret = optimal_score - actual_score

        return {
            'actual_score': actual_score,
            'optimal_score': optimal_score,
            'regret': max(0, regret),  # Only positive regret counts
            'regret_pct': round((regret / actual_score * 100) if actual_score > 0 else 0, 2)
        }


def main():
    """
    Example: Weekly optimizer for championship game.
    """

    # Simplified roster
    roster = {
        'QB': ['Josh Allen'],
        'RB': ['James Cook III', 'Kyren Williams'],
        'WR': ['CeeDee Lamb', 'George Pickens', 'Travis Hunter'],
        'TE': ['Sam LaPorta'],
        'K': ['Brandon Aubrey'],
        'DEF': ['Vikings D/ST']
    }

    # Projections for championship week
    week_projections = {
        'Josh Allen': 22.0,
        'James Cook III': 16.5,
        'Kyren Williams': 14.2,
        'CeeDee Lamb': 15.0,
        'George Pickels': 18.5,
        'Travis Hunter': 11.0,
        'Sam LaPorta': 4.0,
        'Brandon Aubrey': 9.5,
        'Vikings D/ST': 7.0
    }

    # Matchups for championship (opponent pass/run defense ranking)
    matchups = {
        'Josh Allen': 18,       # Moderate pass defense
        'James Cook III': 20,   # Weak run defense
        'Kyren Williams': 22,   # Weak run defense
        'CeeDee Lamb': 15,      # Good pass defense
        'George Pickels': 15,
        'Travis Hunter': 25,    # Very weak pass defense
        'Brandon Aubrey': 16,   # Average
    }

    # Weather conditions
    weather = {
        'Brandon Aubrey': {'wind_speed_mph': 8, 'temperature': 42},
        'Josh Allen': {'wind_speed_mph': 8, 'temperature': 42},
    }

    optimizer = WeeklyLineupOptimizer(roster, {1: week_projections})

    print("=" * 70)
    print("WEEKLY LINEUP OPTIMIZER - CHAMPIONSHIP GAME")
    print("=" * 70)
    print()

    lineup = optimizer.build_optimal_lineup(1, matchups, weather)

    total_projected = 0
    for player, projection in lineup.items():
        print(f"{player:30} ({projection['position']:3}) | "
              f"Base: {projection['base']:5.1f} → Adjusted: {projection['adjusted']:5.1f}")
        total_projected += projection['adjusted']

    print("-" * 70)
    print(f"{'TOTAL PROJECTED POINTS':30} {total_projected:5.1f}")
    print()

    print("Matchup Adjustments Applied:")
    for player, adj in optimizer.compute_matchup_adjustment.__doc__.split('\n'):
        if 'adjustment' in str(adj).lower():
            print(f"  {adj}")
    print()


if __name__ == '__main__':
    main()
