#!/usr/bin/env python3
"""
Fetch ESPN Fantasy Football League Data

This script retrieves your league's standings, team, and roster data from ESPN.
It requires your ESPN authentication cookies to work with private leagues.

Usage:
    1. Get your ESPN cookies:
       - Open ESPN in your browser
       - Sign in to your account
       - Open Developer Tools (F12)
       - Go to Application → Cookies → ESPN domain
       - Copy the values for 'espn_s2' and 'SWID'

    2. Run this script:
       export ESPN_S2='your_espn_s2_value_here'
       export ESPN_SWID='{your_swid_value_here}'
       python3 fetch_espn_league_data.py

    3. The script will save the data to 'espn_league_2025_data.json'
"""

import json
import os
import sys

try:
    import requests
except ImportError:
    print("Error: requests module not found.")
    print("Install it with: pip install requests")
    sys.exit(1)

LEAGUE_ID = 1461054739
SEASON = 2025
TEAM_ID = 3  # Your team

# API endpoint
url = (
    "https://lm-api-reads.fantasy.espn.com/apis/v3/games/ffl"
    f"/seasons/{SEASON}/segments/0/leagues/{LEAGUE_ID}"
)

# Get cookies from environment variables
cookies = {}
espn_s2 = os.getenv("ESPN_S2")
espn_swid = os.getenv("ESPN_SWID")

if not espn_s2 or not espn_swid:
    print("Error: ESPN_S2 and ESPN_SWID environment variables not set.")
    print("\nTo get your cookies:")
    print("1. Open ESPN.com in your browser and sign in")
    print("2. Press F12 to open Developer Tools")
    print("3. Go to Application → Cookies → ESPN domain")
    print("4. Find 'espn_s2' and 'SWID' cookies")
    print("5. Run:")
    print("   export ESPN_S2='your_espn_s2_value'")
    print("   export ESPN_SWID='{your_swid_value}'")
    print("   python3 fetch_espn_league_data.py")
    sys.exit(1)

cookies["espn_s2"] = espn_s2
cookies["SWID"] = espn_swid

print(f"Fetching league data from ESPN (League {LEAGUE_ID}, Season {SEASON})...")
print(f"Using cookies: espn_s2={'*' * 10}..., SWID={espn_swid[:10]}...")

try:
    response = requests.get(
        url,
        params={"view": ["mTeam", "mStandings", "mRoster", "mMatchup"]},
        cookies=cookies,
        timeout=30,
    )

    if response.status_code == 401 or response.status_code == 403:
        print(f"\nError: ESPN rejected access (HTTP {response.status_code})")
        print("Your ESPN_S2 or ESPN_SWID cookies may be expired or invalid.")
        print("Try getting fresh cookies from your browser.")
        sys.exit(1)

    response.raise_for_status()

    try:
        data = response.json()
    except ValueError:
        print("Error: ESPN returned a non-JSON response.")
        print(f"Response: {response.text[:500]}")
        sys.exit(1)

    # Check if we got data
    if "messages" in data and not data.get("teams"):
        print(f"Error: {data['messages']}")
        sys.exit(1)

    # Save to file
    output_file = "espn_league_2025_data.json"
    with open(output_file, "w") as f:
        json.dump(data, f, indent=2)

    print(f"✅ Data saved to: {output_file}")

    # Parse and display team standings
    teams = data.get("teams", [])
    if not teams:
        print("Warning: No teams found in response.")
        sys.exit(1)

    print(f"\n{'='*80}")
    print("LEAGUE STANDINGS")
    print(f"{'='*80}")
    print(f"{'Team':<30} {'Record':<12} {'PF':<12} {'PA':<12}")
    print(f"{'-'*80}")

    for team in teams:
        name = (
            team.get("name")
            or " ".join(
                part
                for part in [team.get("location"), team.get("nickname")]
                if part
            )
            or f"Team {team['id']}"
        )
        record = team.get("record", {}).get("overall", {})
        wins = record.get("wins", 0)
        losses = record.get("losses", 0)
        ties = record.get("ties", 0)
        pf = record.get("pointsFor", 0)
        pa = record.get("pointsAgainst", 0)

        record_str = f"{wins}-{losses}-{ties}"
        print(f"{name:<30} {record_str:<12} {pf:<12.2f} {pa:<12.2f}")

    # Find and display your team's roster
    print(f"\n{'='*80}")
    print("YOUR TEAM ROSTER")
    print(f"{'='*80}")

    your_team = next((t for t in teams if t["id"] == TEAM_ID), None)
    if your_team:
        print(f"Team: {your_team.get('name', 'Unknown')}")
        print(f"Owner: {your_team.get('owner', {}).get('displayName', 'Unknown')}")

        roster = your_team.get("roster", {}).get("entries", [])
        if roster:
            print(f"\n{'Player':<25} {'Position':<4} {'Team':<4} {'Points':<10}")
            print(f"{'-'*80}")
            for entry in roster:
                player = entry.get("playerPoolEntry", {}).get("player", {})
                name = player.get("fullName", "Unknown")
                position = player.get("defaultPositionId", "?")
                team = player.get("proTeamId", "?")
                stats = entry.get("stats", [])
                points = sum(s.get("stat", {}).get("value", 0) for s in stats if isinstance(s.get("stat"), dict))

                print(f"{name:<25} {position:<4} {team:<4} {points:<10.1f}")
        else:
            print("No roster data available.")
    else:
        print(f"Your team (ID {TEAM_ID}) not found in league data.")

    print(f"\n✅ Full league data saved to: {output_file}")
    print("You can analyze this JSON file for detailed statistics.")

except requests.exceptions.RequestException as exc:
    print(f"Error: Failed to fetch data: {exc}")
    sys.exit(1)
