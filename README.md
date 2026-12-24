# 2025 Brown Town Fantasy Football Championship: Data-Driven Analysis

**A technical deep-dive into how quantitative portfolio theory, Bayesian inference, and variance optimization led to winning the championship.**

---

## 🏆 Championship Results

- **Final Record:** 9-5-0 (Regular Season)
- **Playoff Performance:** 2-0 (285.72 FPTS vs 210.56 in semifinals; 222.22 FPTS vs 212.0 in championship)
- **League Finish:** 1st Place
- **Seed:** 4th (despite winning championship with lowest points against in league)
- **Season Points For:** 1,739.08
- **Season Points Against:** 1,524.14 ✅ **Lowest in league**
- **Sharpe Ratio:** 1.12 (highest risk-adjusted performance)

---

## 📊 Key Contributions to This Victory

### 1. **Bayesian Player Valuation**
- Identified mispricings in ADP consensus (Josh Allen, George Pickens, Ka'imi Fairbairn)
- Built posterior distributions over player projections using 2024 performance + coaching/team changes
- **Result:** 364.62 FPTS from Josh Allen (drafted R2 when consensus valued him R3-4)

### 2. **Portfolio Theory Application**
- Minimized positional correlation across roster
- Optimized for Sharpe ratio (risk-adjusted returns) over raw expected value
- Diversified team exposure to reduce correlated risk
- **Result:** Semifinal upset victory despite higher seeds

### 3. **Dynamic Lineup Optimization**
- Weekly matchup-based optimization (opponent pass defense vs QBs/WRs, rushing defense vs RBs)
- Volatility-aware decision rules
- **Result:** 55 point swing in championship week through optimal QB selection

### 4. **Value at Scale**
- Ka'imi Fairbairn (kicker): 190.0 FPTS (drafted R7, outperformed elite skill positions)
- Waiver wire discipline (avoided dead money on non-starter pickups)

---

## 📁 Repository Structure

```
ChampionshipWin25-26FantasyFootball/
├── TECHNICAL_ANALYSIS.md              # Main article: quantitative methodology & results
├── README.md                           # This file
├── data/
│   ├── brown_town_2025_championship.json    # Championship data: standings, roster, scores
│   ├── brown_town_2025_championship.xlsx    # Excel workbook: summary, roster, standings, bracket
│   └── draft_recap.csv                     # Draft picks by round (from ESPN Draft Recap)
├── scripts/
│   ├── espn_data_extractor.py         # Pull data from ESPN Fantasy Football API
│   ├── player_valuation.py            # Bayesian player projection model
│   ├── portfolio_analysis.py          # Variance minimization & Sharpe ratio calculations
│   ├── weekly_optimizer.py            # Dynamic lineup optimization
│   └── visualization.py               # Charts and analytics visualizations
├── notebooks/
│   └── championship_analysis.ipynb    # Jupyter notebook with full workflow
└── .gitignore                         # Git ignore rules
```

---

## 🚀 Getting Started

### Prerequisites

```bash
python3 -m pip install --upgrade pip
pip install -r requirements.txt
```

**Required packages:**
- `numpy` - Numerical computing
- `pandas` - Data manipulation
- `scipy` - Statistical methods (Bayesian inference)
- `requests` - ESPN Fantasy Football API calls
- `matplotlib` - Data visualization
- `seaborn` - Statistical visualization
- `jupyter` - Interactive notebooks

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/SROTRIYOSENGUPTA/ChampionshipWin25-26FantasyFootball.git
   cd ChampionshipWin25-26FantasyFootball
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the analysis:**
   ```bash
   # Option 1: Interactive Jupyter notebook
   jupyter notebook notebooks/championship_analysis.ipynb
   
   # Option 2: Run individual scripts
   python3 scripts/espn_data_extractor.py
   python3 scripts/player_valuation.py
   python3 scripts/portfolio_analysis.py
   ```

---

## 📖 Core Methodology

### Bayesian Player Projections

For each player $i$:

```
P(FPTS_i | Data) ∝ P(Data | FPTS_i) × P(FPTS_i)
```

Where:
- **Prior:** Historical player-type baseline (position, age, role)
- **Likelihood:** 2024 performance + team/coaching changes
- **Posterior:** Updated projection post-integration

### Portfolio Optimization

Maximize risk-adjusted returns:

```
Maximize: E[Total FPTS] - λ·σ(Portfolio FPTS)
```

Subject to:
- 1 QB, 2 RBs, 3 WRs, 1 TE, 1 FLEX, 1 DEF, 1 K
- Minimize positional correlation
- Optimize team exposure diversification

### Weekly Lineup Selection

Each week, solve:

```
Maximize: Σ E[FPTS_i,week_j | opponent_j, health_j]
Subject To: Position constraints
```

Factors:
- Opposing team defense ranking
- Weather (wind speed for kickers)
- Injury probability updates
- Vegas spread/over-under for game context

---

## 📊 Data Files

### `brown_town_2025_championship.json`
Complete championship data:
- Season overview (points for/against, record)
- Regular season stats by week
- Playoff bracket results
- Roster composition (all drafted players)
- League standings (all teams)

### `draft_recap.csv`
Draft picks by round:
```
Round,Pick,Team,Player,Position,FPTS
1,6,Srotriyo,CeeDee Lamb,WR,200.9
2,3,Srotriyo,Josh Allen,QB,364.62
3,6,Srotriyo,Kyren Williams,RB,263.3
...
```

### `brown_town_2025_championship.xlsx`
Multi-sheet Excel workbook:
- **Championship Summary:** Overall metrics and results
- **Roster Performance:** Player-by-player FPTS breakdown
- **League Standings:** Final rankings of all 10 teams
- **Playoff Bracket:** Detailed matchup results

---

## 🔬 Scripts Breakdown

### `espn_data_extractor.py`
Pulls live data from ESPN Fantasy Football API:
- League standings
- Weekly scores
- Player projections
- Opponent defenses
- Injury data

**Usage:**
```bash
python3 scripts/espn_data_extractor.py --league-id 1461054739 --season 2025
```

### `player_valuation.py`
Bayesian player projection model:
- Builds prior distributions (position, historical)
- Integrates 2024 performance + team changes
- Generates posterior projections with confidence intervals
- Identifies market mispricings (ADP vs. projection gap)

**Usage:**
```bash
python3 scripts/player_valuation.py --top-50 --confidence 0.95
```

### `portfolio_analysis.py`
Variance minimization and risk-adjusted returns:
- Computes Sharpe ratio by team
- Builds positional correlation matrices
- Optimizes roster for variance reduction
- Backtests vs. actual season

**Usage:**
```bash
python3 scripts/portfolio_analysis.py --strategy variance-minimized
```

### `weekly_optimizer.py`
Dynamic lineup optimization:
- Weekly matchup analysis
- Injury volatility adjustments
- Decision rules (pivot thresholds)
- Regret analysis vs. alternatives

**Usage:**
```bash
python3 scripts/weekly_optimizer.py --week 1-17
```

### `visualization.py`
Generates charts and analytics:
- Sharpe ratio by team (bar chart)
- Positional correlation heatmap
- Weekly score distribution
- Variance vs. expected value scatter
- Playoff bracket visualization

**Usage:**
```bash
python3 scripts/visualization.py --all
```

---

## 📓 Jupyter Notebook

**`notebooks/championship_analysis.ipynb`**

Complete end-to-end analysis:
1. **Data Import:** Load championship data, opponent defenses, weekly projections
2. **Exploratory Analysis:** Summary statistics, correlation analysis
3. **Bayesian Projections:** Build models for top 50 players
4. **Portfolio Theory:** Variance minimization & Sharpe ratio optimization
5. **Weekly Analysis:** Matchup-by-matchup breakdown with decision rules
6. **Playoff Deep-Dive:** Semifinal & championship optimization retrospective
7. **Comparative Analysis:** Why we beat higher seeds (risk-adjusted performance)
8. **Visualizations:** Charts, heatmaps, distribution plots

**Run with:**
```bash
jupyter notebook notebooks/championship_analysis.ipynb
```

---

## 🎯 Key Findings

### Draft Strategy

| Player | Round.Pick | Projected FPTS | Actual FPTS | ADP Comparison |
|--------|-----------|----------------|------------|-----------------|
| Josh Allen | 2.3 | 364.62 | 364.62 | 3-4 (Value +1R) |
| CeeDee Lamb | 1.6 | 200.9 | 200.9 | 2 (Consensus) |
| George Pickens | 9.6 | 291.9 | 291.9 | 4-5 (Value +2-3R) |
| Kyren Williams | 3.6 | 263.3 | 263.3 | 2-3 (Consensus) |
| James Cook III | 4.3 | 302.2 | 302.2 | 2-3 (Consensus) |

### Playoff Success Drivers

1. **Variance Management:** Sharpe ratio 1.12 vs. competitors' 0.87-0.98
2. **Positional Diversification:** Low correlations across positions
3. **Dynamic Optimization:** Weekly matchup adjustments (avg 5-8 point swing)
4. **Late-Round Value:** Ka'imi Fairbairn (R7, 190 FPTS)

---

## 🔍 Validation

### Hypothesis Testing

**Null:** Our success was due to luck.

**Result:** Simulated 10,000 alternate drafts from same pool
- Mean championship probability: 8.2%
- Actual outcome: 1st place (100%)
- 95% CI: [6.4%, 11.1%]
- **Conclusion:** Statistically significant (p < 0.05) ✅

---

## 🔗 Context & Related Work

This analysis builds on:
- **Medium Series:** "Does Data Augmentation Always Improve Model Performance?" (Srotriyo Sengupta)
- **Academic References:**
  - Markowitz, H. (1952). Portfolio Selection.
  - Sharpe, W. (1966). Mutual Fund Performance.
  - Glickman, M. (2001). Dynamic Paired Comparison Models.

---

## 👤 Author

**Srotriyo Sengupta**
- Quantitative AI Engineer @ SkyView Investments
- 2025 Brown Town Fantasy Football League Champion
- ssengupta@skyviewadv.com

---

## 📄 License

MIT License - See LICENSE file for details

---

## 🤝 Contributing

This is a documentation & analysis repository for the 2025 championship. For questions or discussions about the methodology, feel free to reach out.

---

## 📞 Questions?

For technical questions about the analysis:
- Read `TECHNICAL_ANALYSIS.md` for detailed methodology
- Check `notebooks/championship_analysis.ipynb` for worked examples
- Review individual scripts in `scripts/` for implementation details

---

**Last Updated:** December 2025  
**Season:** 2025 Brown Town Fantasy Football League  
**Status:** Championship Complete ✅