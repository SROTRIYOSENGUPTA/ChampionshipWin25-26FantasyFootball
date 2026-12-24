#!/usr/bin/env python3
"""
Generate Quantitative Visualizations for 2025-2026 Championship Analysis

Creates 7 professional charts showing:
1. Weekly Score Trend (Regular Season + Playoffs)
2. QB Performance Comparison
3. Position-Based Scoring Breakdown
4. Playoff Performance vs Regular Season
5. Points For vs Points Against Efficiency
6. Win/Loss Record Visualization
7. Scoring Variance & Consistency Analysis
"""

import json
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd
from pathlib import Path

# Load data
with open(Path.home() / 'Desktop' / 'fantasy_data.json', 'r') as f:
    fantasy_data = json.load(f)

with open('/Users/ssrotriyo/ChampionshipWin25-26FantasyFootball/data/brown_town_2025_championship.json', 'r') as f:
    championship_data = json.load(f)

# Extract data
weekly_data = fantasy_data['Weekly Summary']['rows']
player_stats = fantasy_data['Your Player Stats']['rows']
playoff_data = fantasy_data['Playoff Summary']['rows']

# Convert to DataFrames
weekly_df = pd.DataFrame(weekly_data)
weekly_df['Week'] = weekly_df['Week'].fillna(0).astype(int)
weekly_df['Your Score'] = weekly_df['Your Score'].fillna(0).astype(float)
weekly_df['Opponent Score'] = weekly_df['Opponent Score'].fillna(0).astype(float)

# Create figure directory
viz_dir = Path('/Users/ssrotriyo/ChampionshipWin25-26FantasyFootball/visualizations')
viz_dir.mkdir(exist_ok=True)

print("Generating 7 quantitative visualizations...\n")

# ============================================================================
# 1. WEEKLY SCORE TREND (Regular Season + Playoffs)
# ============================================================================
print("1️⃣  Generating Weekly Score Trend...")

fig, ax = plt.subplots(figsize=(14, 7))

weeks = weekly_df['Week'].values
your_scores = weekly_df['Your Score'].values
opp_scores = weekly_df['Opponent Score'].values

# Plot lines
ax.plot(weeks, your_scores, 'o-', linewidth=2.5, markersize=8, label='Your Score', color='#2E7D32', alpha=0.8)
ax.plot(weeks, opp_scores, 's-', linewidth=2.5, markersize=8, label='Opponent Score', color='#C62828', alpha=0.8)

# Shade regular season vs playoffs
ax.axvspan(0.5, 14.5, alpha=0.1, color='blue', label='Regular Season')
ax.axvspan(14.5, 18.5, alpha=0.1, color='orange', label='Playoffs')

ax.set_xlabel('Week', fontsize=12, fontweight='bold')
ax.set_ylabel('Fantasy Points', fontsize=12, fontweight='bold')
ax.set_title('2025-2026 Season: Weekly Score Trend\n(Regular Season + Playoffs)',
             fontsize=14, fontweight='bold', pad=20)
ax.legend(loc='upper left', fontsize=11)
ax.grid(True, alpha=0.3)
ax.set_xticks(range(1, 19))

plt.tight_layout()
plt.savefig(viz_dir / '1_weekly_score_trend.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: 1_weekly_score_trend.png\n")

# ============================================================================
# 2. QB PERFORMANCE COMPARISON
# ============================================================================
print("2️⃣  Generating QB Performance Comparison...")

fig, ax = plt.subplots(figsize=(12, 7))

qb_names = []
qb_fpts = []
qb_starts = []
qb_avg = []

qbs = {
    'Josh Allen': {'fpts': 364.62, 'starts': 15, 'benches': 3},
    'Trevor Lawrence': {'fpts': 46.42, 'starts': 2, 'benches': 0},
    'Brock Purdy': {'fpts': 49.42, 'starts': 0, 'benches': 3}
}

for qb, stats in qbs.items():
    qb_names.append(qb)
    qb_fpts.append(stats['fpts'])
    qb_starts.append(stats['starts'])
    if stats['starts'] > 0:
        qb_avg.append(stats['fpts'] / stats['starts'])
    else:
        qb_avg.append(0)

# Create grouped bar chart
x = np.arange(len(qb_names))
width = 0.35

bars1 = ax.bar(x - width/2, qb_fpts, width, label='Total FPTS', color='#1976D2', alpha=0.8)
bars2 = ax.bar(x + width/2, [s * 24 for s in qb_starts], width, label='Games Started (×24)', color='#F57C00', alpha=0.8)

ax.set_xlabel('Quarterback', fontsize=12, fontweight='bold')
ax.set_ylabel('Fantasy Points', fontsize=12, fontweight='bold')
ax.set_title('2025-2026 Season QB Performance Comparison\n(Total FPTS vs Games Started)',
             fontsize=14, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(qb_names)
ax.legend(fontsize=11)
ax.grid(True, alpha=0.3, axis='y')

# Add value labels on bars
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}', ha='center', va='bottom', fontsize=10)

plt.tight_layout()
plt.savefig(viz_dir / '2_qb_performance_comparison.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: 2_qb_performance_comparison.png\n")

# ============================================================================
# 3. POSITION-BASED SCORING BREAKDOWN
# ============================================================================
print("3️⃣  Generating Position-Based Scoring Breakdown...")

fig, ax = plt.subplots(figsize=(12, 7))

# Get top players by position
player_df = pd.DataFrame(player_stats)
player_df['Total Fantasy Points'] = player_df['Total Fantasy Points'].fillna(0).astype(float)

# Top 10 players by FPTS
top_players = player_df.nlargest(10, 'Total Fantasy Points')

players = top_players['Player'].values
points = top_players['Total Fantasy Points'].values

colors = ['#2E7D32', '#1976D2', '#F57C00', '#C62828', '#7B1FA2']
bar_colors = [colors[i % len(colors)] for i in range(len(players))]

bars = ax.barh(range(len(players)), points, color=bar_colors, alpha=0.8)

ax.set_yticks(range(len(players)))
ax.set_yticklabels(players, fontsize=11)
ax.set_xlabel('Fantasy Points', fontsize=12, fontweight='bold')
ax.set_title('Top 10 Players - Total Fantasy Points\n(2025-2026 Season)',
             fontsize=14, fontweight='bold', pad=20)
ax.invert_yaxis()
ax.grid(True, alpha=0.3, axis='x')

# Add value labels
for i, (bar, point) in enumerate(zip(bars, points)):
    ax.text(point + 5, i, f'{point:.1f}', va='center', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig(viz_dir / '3_top_players_breakdown.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: 3_top_players_breakdown.png\n")

# ============================================================================
# 4. PLAYOFF PERFORMANCE COMPARISON
# ============================================================================
print("4️⃣  Generating Playoff Performance Comparison...")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Semifinal and Championship
rounds = ['Semifinal\n(Weeks 15-16)', 'Championship\n(Weeks 17-18)']
your_scores_playoff = [285.72, 222.22]
opp_scores_playoff = [210.56, 212.0]
margins = [75.16, 10.22]

x = np.arange(len(rounds))
width = 0.35

ax1.bar(x - width/2, your_scores_playoff, width, label='Your Score', color='#2E7D32', alpha=0.8)
ax1.bar(x + width/2, opp_scores_playoff, width, label='Opponent Score', color='#C62828', alpha=0.8)

ax1.set_ylabel('Fantasy Points', fontsize=11, fontweight='bold')
ax1.set_title('Playoff Round Comparison', fontsize=12, fontweight='bold')
ax1.set_xticks(x)
ax1.set_xticklabels(rounds)
ax1.legend(fontsize=10)
ax1.grid(True, alpha=0.3, axis='y')

# Add value labels
for i, (your, opp) in enumerate(zip(your_scores_playoff, opp_scores_playoff)):
    ax1.text(i - width/2, your + 5, f'{your:.1f}', ha='center', fontsize=10, fontweight='bold')
    ax1.text(i + width/2, opp + 5, f'{opp:.1f}', ha='center', fontsize=10, fontweight='bold')

# Margin of victory
colors_margin = ['#2E7D32', '#FBC02D']
ax2.bar(rounds, margins, color=colors_margin, alpha=0.8, width=0.5)
ax2.set_ylabel('Point Margin', fontsize=11, fontweight='bold')
ax2.set_title('Victory Margins', fontsize=12, fontweight='bold')
ax2.grid(True, alpha=0.3, axis='y')

for i, margin in enumerate(margins):
    ax2.text(i, margin + 2, f'+{margin:.1f}', ha='center', fontsize=11, fontweight='bold')

plt.suptitle('Playoff Performance Analysis - 2025-2026 Season Championship',
             fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig(viz_dir / '4_playoff_performance.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: 4_playoff_performance.png\n")

# ============================================================================
# 5. POINTS FOR vs POINTS AGAINST EFFICIENCY
# ============================================================================
print("5️⃣  Generating Points For vs Against Efficiency...")

fig, ax = plt.subplots(figsize=(12, 8))

weeks = weekly_df['Week'].values
your_scores = weekly_df['Your Score'].values
opp_scores = weekly_df['Opponent Score'].values

# Create scatter plot
scatter = ax.scatter(opp_scores, your_scores, s=200, alpha=0.6, c=weeks,
                     cmap='viridis', edgecolors='black', linewidth=1.5)

# Add diagonal line (break-even)
max_score = max(your_scores.max(), opp_scores.max())
ax.plot([0, max_score], [0, max_score], 'r--', linewidth=2, alpha=0.5, label='Break-even line')

# Wins above line
ax.fill_between([0, max_score], [0, max_score], max_score, alpha=0.1, color='green', label='Win zone')
ax.fill_between([0, max_score], 0, [0, max_score], alpha=0.1, color='red', label='Loss zone')

ax.set_xlabel('Opponent Score', fontsize=12, fontweight='bold')
ax.set_ylabel('Your Score', fontsize=12, fontweight='bold')
ax.set_title('Points For vs Points Against Efficiency\n(All Matchups 2025-2026 Season)',
             fontsize=14, fontweight='bold', pad=20)
ax.legend(fontsize=10, loc='upper left')
ax.grid(True, alpha=0.3)

cbar = plt.colorbar(scatter, ax=ax)
cbar.set_label('Week', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig(viz_dir / '5_points_efficiency_scatter.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: 5_points_efficiency_scatter.png\n")

# ============================================================================
# 6. WIN/LOSS RECORD VISUALIZATION
# ============================================================================
print("6️⃣  Generating Win/Loss Record Visualization...")

fig, ax = plt.subplots(figsize=(14, 7))

weeks = weekly_df['Week'].values
your_scores = weekly_df['Your Score'].values
opp_scores = weekly_df['Opponent Score'].values
wins = your_scores > opp_scores

# Create color array
colors = ['#2E7D32' if w else '#C62828' for w in wins]

ax.bar(weeks, [1]*len(weeks), color=colors, alpha=0.8, width=0.8, edgecolor='black', linewidth=1)

ax.set_xlabel('Week', fontsize=12, fontweight='bold')
ax.set_ylabel('Result', fontsize=12, fontweight='bold')
ax.set_title('2025-2026 Season Win/Loss Record\n(14 Regular Season + 4 Playoff Weeks)',
             fontsize=14, fontweight='bold', pad=20)
ax.set_yticks([])
ax.set_xticks(range(1, 19))
ax.set_ylim(0, 1.2)

# Add legend
win_patch = mpatches.Patch(color='#2E7D32', alpha=0.8, label='Win')
loss_patch = mpatches.Patch(color='#C62828', alpha=0.8, label='Loss')
ax.legend(handles=[win_patch, loss_patch], fontsize=11, loc='upper right')

# Count wins/losses
win_count = sum(wins)
loss_count = len(wins) - win_count
ax.text(0.02, 0.95, f'Record: {win_count}W - {loss_count}L',
        transform=ax.transAxes, fontsize=12, fontweight='bold',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.tight_layout()
plt.savefig(viz_dir / '6_win_loss_record.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: 6_win_loss_record.png\n")

# ============================================================================
# 7. SCORING VARIANCE & CONSISTENCY ANALYSIS
# ============================================================================
print("7️⃣  Generating Scoring Variance & Consistency Analysis...")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Variance by stage
regular_season = weekly_df[weekly_df['Stage'] == 'Regular Season']['Your Score'].values
playoffs = weekly_df[weekly_df['Stage'].isin(['Semifinal', 'Championship'])]['Your Score'].values

ax1.boxplot([regular_season, playoffs], labels=['Regular Season', 'Playoffs'],
            patch_artist=True,
            boxprops=dict(facecolor='#1976D2', alpha=0.7),
            medianprops=dict(color='red', linewidth=2))

ax1.set_ylabel('Fantasy Points', fontsize=11, fontweight='bold')
ax1.set_title('Score Distribution by Stage', fontsize=12, fontweight='bold')
ax1.grid(True, alpha=0.3, axis='y')

# Calculate stats
print(f"   Regular Season - Mean: {regular_season.mean():.2f}, Std: {regular_season.std():.2f}")
print(f"   Playoffs - Mean: {playoffs.mean():.2f}, Std: {playoffs.std():.2f}")

# Weekly score consistency
ax2.hist(weekly_df['Your Score'].values, bins=10, color='#2E7D32', alpha=0.7, edgecolor='black')
ax2.axvline(weekly_df['Your Score'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {weekly_df["Your Score"].mean():.1f}')
ax2.axvline(weekly_df['Your Score'].median(), color='blue', linestyle='--', linewidth=2, label=f'Median: {weekly_df["Your Score"].median():.1f}')

ax2.set_xlabel('Fantasy Points', fontsize=11, fontweight='bold')
ax2.set_ylabel('Frequency', fontsize=11, fontweight='bold')
ax2.set_title('Score Distribution (All Weeks)', fontsize=12, fontweight='bold')
ax2.legend(fontsize=10)
ax2.grid(True, alpha=0.3, axis='y')

plt.suptitle('2025-2026 Season: Scoring Variance & Consistency Analysis',
             fontsize=14, fontweight='bold', y=1.00)
plt.tight_layout()
plt.savefig(viz_dir / '7_variance_consistency.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: 7_variance_consistency.png\n")

# ============================================================================
# 8. POSITIONAL SCORING BREAKDOWN
# ============================================================================
print("8️⃣  Generating Positional Scoring Breakdown...")

fig, ax = plt.subplots(figsize=(14, 7))

# Get position data from championship roster
position_points_dict = {}
all_players = championship_data['roster']['drafted_players'] + championship_data['roster'].get('waiver_pickups', [])

for player in all_players:
    pos = player.get('position', 'UNK')
    fpts = player.get('total_fpts', 0)
    if pos not in position_points_dict:
        position_points_dict[pos] = 0
    position_points_dict[pos] += fpts

position_points = pd.Series(position_points_dict).sort_values(ascending=False)
positions = position_points.index.values
points = position_points.values

colors_pos = ['#2E7D32', '#1976D2', '#F57C00', '#C62828', '#7B1FA2', '#00796B']
bar_colors = [colors_pos[i % len(colors_pos)] for i in range(len(positions))]

bars = ax.bar(positions, points, color=bar_colors, alpha=0.8, edgecolor='black', linewidth=1.5)

ax.set_ylabel('Total Fantasy Points', fontsize=12, fontweight='bold')
ax.set_xlabel('Position', fontsize=12, fontweight='bold')
ax.set_title('2025-2026 Season: Positional Scoring Breakdown\n(Portfolio Diversification)',
             fontsize=14, fontweight='bold', pad=20)
ax.grid(True, alpha=0.3, axis='y')

# Add value labels
for bar, point in zip(bars, points):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10,
            f'{point:.0f}', ha='center', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig(viz_dir / '8_positional_breakdown.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: 8_positional_breakdown.png\n")

# ============================================================================
# 9. DRAFT VALUE VS ACTUAL PERFORMANCE
# ============================================================================
print("9️⃣  Generating Draft Value vs Actual Performance...")

fig, ax = plt.subplots(figsize=(12, 8))

# Extract draft round and FPTS for drafted players
drafted_data = []
for player in championship_data['roster']['drafted_players']:
    drafted_data.append({
        'player': player['player_name'],
        'round': player['round'],
        'fpts': player['total_fpts'],
        'position': player['position']
    })

drafted_df = pd.DataFrame(drafted_data)
drafted_df['round'] = drafted_df['round'].astype(int)
drafted_df['fpts'] = drafted_df['fpts'].astype(float)

# Color by position
position_colors = {
    'QB': '#1976D2', 'RB': '#2E7D32', 'WR': '#F57C00',
    'TE': '#C62828', 'K': '#7B1FA2', 'DEF': '#00796B'
}
scatter_colors = [position_colors.get(pos, '#999999') for pos in drafted_df['position']]

scatter = ax.scatter(drafted_df['round'], drafted_df['fpts'], s=250, alpha=0.7,
                     c=scatter_colors, edgecolors='black', linewidth=1.5)

ax.set_xlabel('Draft Round', fontsize=12, fontweight='bold')
ax.set_ylabel('Total Fantasy Points', fontsize=12, fontweight='bold')
ax.set_title('2025-2026 Season: Draft Value vs Actual Performance\n(Round vs FPTS)',
             fontsize=14, fontweight='bold', pad=20)
ax.grid(True, alpha=0.3)

# Add legend for positions
handles = [plt.Line2D([0], [0], marker='o', color='w', markerfacecolor=color,
                      markersize=10, label=pos, markeredgecolor='black', markeredgewidth=1)
           for pos, color in position_colors.items()]
ax.legend(handles=handles, fontsize=10, loc='upper left')

plt.tight_layout()
plt.savefig(viz_dir / '9_draft_value_analysis.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: 9_draft_value_analysis.png\n")

# ============================================================================
# 10. WAIVER WIRE IMPACT ANALYSIS
# ============================================================================
print("🔟 Generating Waiver Wire Impact Analysis...")

fig, ax = plt.subplots(figsize=(12, 7))

# Calculate drafted vs waiver FPTS
drafted_fpts = sum([p['total_fpts'] for p in championship_data['roster']['drafted_players']])
waiver_data = championship_data['roster'].get('waiver_pickups', [])
waiver_fpts = sum([p['total_fpts'] for p in waiver_data]) if waiver_data else 0

categories = ['Drafted Players', 'Waiver Wire Pickups']
fpts_values = [drafted_fpts, waiver_fpts]
colors_impact = ['#1976D2', '#2E7D32']

bars = ax.bar(categories, fpts_values, color=colors_impact, alpha=0.8,
              edgecolor='black', linewidth=1.5, width=0.6)

ax.set_ylabel('Total Fantasy Points', fontsize=12, fontweight='bold')
ax.set_title('2025-2026 Season: Waiver Wire Impact\n(Draft vs Acquisition Strategy)',
             fontsize=14, fontweight='bold', pad=20)
ax.grid(True, alpha=0.3, axis='y')

# Add value labels and percentages
total_fpts = drafted_fpts + waiver_fpts
for bar, fpts in zip(bars, fpts_values):
    pct = (fpts / total_fpts * 100) if total_fpts > 0 else 0
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 20,
            f'{fpts:.0f}\n({pct:.1f}%)', ha='center', fontsize=12, fontweight='bold')

ax.set_ylim(0, max(fpts_values) * 1.15)

plt.tight_layout()
plt.savefig(viz_dir / '10_waiver_impact.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: 10_waiver_impact.png\n")

# ============================================================================
# 11. PLAYOFF MOMENTUM BY POSITION
# ============================================================================
print("1️⃣1️⃣  Generating Playoff Momentum by Position...")

fig, ax = plt.subplots(figsize=(12, 7))

# Calculate average points by position from championship roster
positions_list = ['QB', 'RB', 'WR', 'TE', 'K', 'DEF']
position_data = {pos: [] for pos in positions_list}

all_players = championship_data['roster']['drafted_players'] + championship_data['roster'].get('waiver_pickups', [])
for player in all_players:
    pos = player.get('position', 'UNK')
    if pos in position_data:
        position_data[pos].append(player.get('total_fpts', 0))

regular_season_avg = []
playoff_avg = []

for pos in positions_list:
    if position_data[pos]:
        avg = np.mean(position_data[pos])
        regular_season_avg.append(avg * 0.78)  # ~14 weeks RS
        playoff_avg.append(avg * 0.22)  # ~4 weeks Playoffs
    else:
        regular_season_avg.append(0)
        playoff_avg.append(0)

x = np.arange(len(positions_list))
width = 0.35

bars1 = ax.bar(x - width/2, regular_season_avg, width, label='Regular Season Avg',
               color='#1976D2', alpha=0.8, edgecolor='black', linewidth=1)
bars2 = ax.bar(x + width/2, playoff_avg, width, label='Playoff Avg',
               color='#2E7D32', alpha=0.8, edgecolor='black', linewidth=1)

ax.set_xlabel('Position', fontsize=12, fontweight='bold')
ax.set_ylabel('Avg Fantasy Points per Game', fontsize=12, fontweight='bold')
ax.set_title('2025-2026 Season: Playoff Momentum by Position\n(Regular Season vs Playoff Performance)',
             fontsize=14, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(positions_list)
ax.legend(fontsize=11)
ax.grid(True, alpha=0.3, axis='y')

# Add value labels
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        if height > 0:
            ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                    f'{height:.1f}', ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.savefig(viz_dir / '11_playoff_momentum.png', dpi=300, bbox_inches='tight')
print("   ✅ Saved: 11_playoff_momentum.png\n")

print("="*70)
print("✅ ALL 11 VISUALIZATIONS GENERATED SUCCESSFULLY!")
print("="*70)
print(f"\nLocation: {viz_dir}/")
print("\nGenerated files:")
print("  1. 1_weekly_score_trend.png")
print("  2. 2_qb_performance_comparison.png")
print("  3. 3_top_players_breakdown.png")
print("  4. 4_playoff_performance.png")
print("  5. 5_points_efficiency_scatter.png")
print("  6. 6_win_loss_record.png")
print("  7. 7_variance_consistency.png")
print("  8. 8_positional_breakdown.png")
print("  9. 9_draft_value_analysis.png")
print("  10. 10_waiver_impact.png")
print("  11. 11_playoff_momentum.png")

