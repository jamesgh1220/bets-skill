import json
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from scripts.calc_engine import run_ensemble, load_model_config
from scripts.selection import select_portfolio

matches_data = [
    {
        "id": "shakhtar_sporting",
        "name": "Shakhtar Donetsk vs Sporting CP",
        "league": "Champions League",
        "home_team": "Shakhtar Donetsk",
        "away_team": "Sporting CP",
        "xg_home_for": 1.25,
        "xg_home_against": 1.65,
        "xg_away_for": 1.85,
        "xg_away_against": 1.10,
        "elo_home": 1640,
        "elo_away": 1810,
        "corners_home_for": 4.5,
        "corners_home_against": 5.6,
        "corners_away_for": 6.2,
        "corners_away_against": 3.8,
        "cards_home_for": 2.4,
        "cards_home_against": 2.1,
        "cards_away_for": 2.0,
        "cards_away_against": 2.3,
        "odds": {
            "1": 3.70, "X": 3.85, "2": 2.02,
            "over_1_5": 1.25, "under_1_5": 4.00,
            "over_2_5": 1.80, "under_2_5": 2.05,
            "over_3_5": 3.05, "under_3_5": 1.38,
            "btts_yes": 1.70, "btts_no": 2.10,
            "1x": 1.80, "x2": 1.28, "12": 1.26,
            "dnb_home": 2.65, "dnb_away": 1.48,
            "over_8_5_corners": 1.46, "under_8_5_corners": 2.65,
            "over_9_5_corners": 1.82, "under_9_5_corners": 1.98,
            "over_10_5_corners": 2.38, "under_10_5_corners": 1.57,
            "over_3_5_cards": 1.40, "under_3_5_cards": 2.90,
            "over_4_5_cards": 1.85, "under_4_5_cards": 1.95,
            "over_5_5_cards": 2.60, "under_5_5_cards": 1.50
        }
    },
    {
        "id": "galatasaray_stuttgart",
        "name": "Galatasaray vs VfB Stuttgart",
        "league": "Champions League",
        "home_team": "Galatasaray",
        "away_team": "VfB Stuttgart",
        "xg_home_for": 1.80,
        "xg_home_against": 1.40,
        "xg_away_for": 1.55,
        "xg_away_against": 1.50,
        "elo_home": 1735,
        "elo_away": 1765,
        "corners_home_for": 5.8,
        "corners_home_against": 4.4,
        "corners_away_for": 5.3,
        "corners_away_against": 4.9,
        "cards_home_for": 2.5,
        "cards_home_against": 2.3,
        "cards_away_for": 2.1,
        "cards_away_against": 2.6,
        "odds": {
            "1": 2.13, "X": 3.50, "2": 3.40,
            "over_1_5": 1.20, "under_1_5": 4.50,
            "over_2_5": 1.68, "under_2_5": 2.20,
            "over_3_5": 2.70, "under_3_5": 1.48,
            "btts_yes": 1.58, "btts_no": 2.35,
            "1x": 1.33, "x2": 1.72, "12": 1.30,
            "dnb_home": 1.55, "dnb_away": 2.45,
            "over_8_5_corners": 1.42, "under_8_5_corners": 2.75,
            "over_9_5_corners": 1.75, "under_9_5_corners": 2.05,
            "over_10_5_corners": 2.25, "under_10_5_corners": 1.62,
            "over_3_5_cards": 1.35, "under_3_5_cards": 3.10,
            "over_4_5_cards": 1.75, "under_4_5_cards": 2.05,
            "over_5_5_cards": 2.45, "under_5_5_cards": 1.55
        }
    },
    {
        "id": "barcelona_astonvilla",
        "name": "FC Barcelona vs Aston Villa",
        "league": "Champions League",
        "home_team": "FC Barcelona",
        "away_team": "Aston Villa",
        "xg_home_for": 2.55,
        "xg_home_against": 1.05,
        "xg_away_for": 1.35,
        "xg_away_against": 1.65,
        "elo_home": 1960,
        "elo_away": 1810,
        "corners_home_for": 6.9,
        "corners_home_against": 3.6,
        "corners_away_for": 4.8,
        "corners_away_against": 5.4,
        "cards_home_for": 1.8,
        "cards_home_against": 2.6,
        "cards_away_for": 2.5,
        "cards_away_against": 2.0,
        "odds": {
            "1": 1.33, "X": 5.80, "2": 9.20,
            "over_1_5": 1.12, "under_1_5": 6.20,
            "over_2_5": 1.42, "under_2_5": 2.90,
            "over_3_5": 2.05, "under_3_5": 1.78,
            "btts_yes": 1.70, "btts_no": 2.12,
            "1x": 1.08, "x2": 3.40, "12": 1.14,
            "dnb_home": 1.10, "dnb_away": 7.00,
            "over_8_5_corners": 1.40, "under_8_5_corners": 2.85,
            "over_9_5_corners": 1.72, "under_9_5_corners": 2.10,
            "over_10_5_corners": 2.20, "under_10_5_corners": 1.65,
            "over_3_5_cards": 1.48, "under_3_5_cards": 2.60,
            "over_4_5_cards": 2.00, "under_4_5_cards": 1.80,
            "over_5_5_cards": 2.85, "under_5_5_cards": 1.42
        }
    },
    {
        "id": "atletico_bayern",
        "name": "Atlético de Madrid vs FC Bayern München",
        "league": "Champions League",
        "home_team": "Atlético de Madrid",
        "away_team": "FC Bayern München",
        "xg_home_for": 1.55,
        "xg_home_against": 1.25,
        "xg_away_for": 1.85,
        "xg_away_against": 1.20,
        "elo_home": 1875,
        "elo_away": 1920,
        "corners_home_for": 5.2,
        "corners_home_against": 4.8,
        "corners_away_for": 6.5,
        "corners_away_against": 3.7,
        "cards_home_for": 2.7,
        "cards_home_against": 2.2,
        "cards_away_for": 1.7,
        "cards_away_against": 2.4,
        "odds": {
            "1": 2.65, "X": 3.55, "2": 2.60,
            "over_1_5": 1.22, "under_1_5": 4.30,
            "over_2_5": 1.75, "under_2_5": 2.10,
            "over_3_5": 2.85, "under_3_5": 1.42,
            "btts_yes": 1.62, "btts_no": 2.25,
            "1x": 1.50, "x2": 1.48, "12": 1.30,
            "dnb_home": 1.90, "dnb_away": 1.88,
            "over_8_5_corners": 1.45, "under_8_5_corners": 2.70,
            "over_9_5_corners": 1.80, "under_9_5_corners": 2.00,
            "over_10_5_corners": 2.35, "under_10_5_corners": 1.60,
            "over_3_5_cards": 1.40, "under_3_5_cards": 2.90,
            "over_4_5_cards": 1.85, "under_4_5_cards": 1.95,
            "over_5_5_cards": 2.60, "under_5_5_cards": 1.50
        }
    },
    {
        "id": "manunited_roma",
        "name": "Manchester United vs AS Roma",
        "league": "Champions League",
        "home_team": "Manchester United",
        "away_team": "AS Roma",
        "xg_home_for": 1.45,
        "xg_home_against": 1.55,
        "xg_away_for": 1.50,
        "xg_away_against": 1.35,
        "elo_home": 1780,
        "elo_away": 1775,
        "corners_home_for": 5.7,
        "corners_home_against": 5.1,
        "corners_away_for": 5.2,
        "corners_away_against": 4.6,
        "cards_home_for": 2.2,
        "cards_home_against": 2.1,
        "cards_away_for": 2.6,
        "cards_away_against": 2.3,
        "odds": {
            "1": 2.30, "X": 3.75, "2": 3.00,
            "over_1_5": 1.24, "under_1_5": 4.10,
            "over_2_5": 1.78, "under_2_5": 2.08,
            "over_3_5": 2.95, "under_3_5": 1.40,
            "btts_yes": 1.65, "btts_no": 2.20,
            "1x": 1.40, "x2": 1.64, "12": 1.28,
            "dnb_home": 1.68, "dnb_away": 2.20,
            "over_8_5_corners": 1.44, "under_8_5_corners": 2.70,
            "over_9_5_corners": 1.78, "under_9_5_corners": 2.02,
            "over_10_5_corners": 2.30, "under_10_5_corners": 1.62,
            "over_3_5_cards": 1.38, "under_3_5_cards": 3.00,
            "over_4_5_cards": 1.80, "under_4_5_cards": 2.00,
            "over_5_5_cards": 2.50, "under_5_5_cards": 1.52
        }
    },
    {
        "id": "feyenoord_inter",
        "name": "Feyenoord vs Inter Milan",
        "league": "Champions League",
        "home_team": "Feyenoord",
        "away_team": "Inter Milan",
        "xg_home_for": 1.40,
        "xg_home_against": 1.60,
        "xg_away_for": 1.95,
        "xg_away_against": 1.15,
        "elo_home": 1720,
        "elo_away": 1905,
        "corners_home_for": 5.5,
        "corners_home_against": 4.9,
        "corners_away_for": 6.1,
        "corners_away_against": 3.9,
        "cards_home_for": 2.1,
        "cards_home_against": 2.0,
        "cards_away_for": 1.8,
        "cards_away_against": 2.2,
        "odds": {
            "1": 3.85, "X": 3.70, "2": 1.85,
            "over_1_5": 1.22, "under_1_5": 4.30,
            "over_2_5": 1.72, "under_2_5": 2.15,
            "over_3_5": 2.80, "under_3_5": 1.44,
            "btts_yes": 1.66, "btts_no": 2.18,
            "1x": 1.95, "x2": 1.26, "12": 1.28,
            "dnb_home": 2.85, "dnb_away": 1.42,
            "over_8_5_corners": 1.45, "under_8_5_corners": 2.70,
            "over_9_5_corners": 1.80, "under_9_5_corners": 2.00,
            "over_10_5_corners": 2.35, "under_10_5_corners": 1.60,
            "over_3_5_cards": 1.45, "under_3_5_cards": 2.70,
            "over_4_5_cards": 1.95, "under_4_5_cards": 1.85,
            "over_5_5_cards": 2.75, "under_5_5_cards": 1.44
        }
    },
    {
        "id": "bodoglimt_lille",
        "name": "FK Bodø/Glimt vs LOSC Lille",
        "league": "Champions League",
        "home_team": "FK Bodø/Glimt",
        "away_team": "LOSC Lille",
        "xg_home_for": 1.75,
        "xg_home_against": 1.40,
        "xg_away_for": 1.45,
        "xg_away_against": 1.55,
        "elo_home": 1690,
        "elo_away": 1745,
        "corners_home_for": 6.3,
        "corners_home_against": 4.1,
        "corners_away_for": 5.0,
        "corners_away_against": 5.2,
        "cards_home_for": 1.8,
        "cards_home_against": 2.4,
        "cards_away_for": 2.3,
        "cards_away_against": 2.0,
        "odds": {
            "1": 1.90, "X": 3.90, "2": 3.85,
            "over_1_5": 1.20, "under_1_5": 4.50,
            "over_2_5": 1.65, "under_2_5": 2.25,
            "over_3_5": 2.65, "under_3_5": 1.50,
            "btts_yes": 1.60, "btts_no": 2.30,
            "1x": 1.28, "x2": 1.90, "12": 1.26,
            "dnb_home": 1.44, "dnb_away": 2.80,
            "over_8_5_corners": 1.42, "under_8_5_corners": 2.75,
            "over_9_5_corners": 1.75, "under_9_5_corners": 2.05,
            "over_10_5_corners": 2.25, "under_10_5_corners": 1.62,
            "over_3_5_cards": 1.42, "under_3_5_cards": 2.80,
            "over_4_5_cards": 1.90, "under_4_5_cards": 1.90,
            "over_5_5_cards": 2.65, "under_5_5_cards": 1.48
        }
    },
    {
        "id": "villarreal_psg",
        "name": "Villarreal CF vs Paris Saint-Germain",
        "league": "Champions League",
        "home_team": "Villarreal CF",
        "away_team": "Paris Saint-Germain",
        "xg_home_for": 1.35,
        "xg_home_against": 1.95,
        "xg_away_for": 2.25,
        "xg_away_against": 1.15,
        "elo_home": 1750,
        "elo_away": 1940,
        "corners_home_for": 4.8,
        "corners_home_against": 5.9,
        "corners_away_for": 6.8,
        "corners_away_against": 3.5,
        "cards_home_for": 2.5,
        "cards_home_against": 2.2,
        "cards_away_for": 1.9,
        "cards_away_against": 2.4,
        "odds": {
            "1": 4.50, "X": 4.35, "2": 1.65,
            "over_1_5": 1.16, "under_1_5": 5.25,
            "over_2_5": 1.55, "under_2_5": 2.45,
            "over_3_5": 2.40, "under_3_5": 1.58,
            "btts_yes": 1.62, "btts_no": 2.30,
            "1x": 2.25, "x2": 1.20, "12": 1.22,
            "dnb_home": 3.40, "dnb_away": 1.32,
            "over_8_5_corners": 1.45, "under_8_5_corners": 2.70,
            "over_9_5_corners": 1.80, "under_9_5_corners": 2.00,
            "over_10_5_corners": 2.35, "under_10_5_corners": 1.60,
            "over_3_5_cards": 1.40, "under_3_5_cards": 2.90,
            "over_4_5_cards": 1.85, "under_4_5_cards": 1.95,
            "over_5_5_cards": 2.60, "under_5_5_cards": 1.50
        }
    },
    {
        "id": "lask_slovan",
        "name": "LASK Linz vs ŠK Slovan Bratislava",
        "league": "Champions League",
        "home_team": "LASK Linz",
        "away_team": "ŠK Slovan Bratislava",
        "xg_home_for": 1.85,
        "xg_home_against": 1.10,
        "xg_away_for": 0.95,
        "xg_away_against": 2.05,
        "elo_home": 1640,
        "elo_away": 1490,
        "corners_home_for": 5.9,
        "corners_home_against": 4.2,
        "corners_away_for": 3.8,
        "corners_away_against": 6.4,
        "cards_home_for": 2.0,
        "cards_home_against": 2.7,
        "cards_away_for": 2.8,
        "cards_away_against": 2.1,
        "odds": {
            "1": 1.48, "X": 4.80, "2": 6.80,
            "over_1_5": 1.22, "under_1_5": 4.30,
            "over_2_5": 1.70, "under_2_5": 2.18,
            "over_3_5": 2.75, "under_3_5": 1.45,
            "btts_yes": 1.75, "btts_no": 2.05,
            "1x": 1.12, "x2": 2.65, "12": 1.20,
            "dnb_home": 1.18, "dnb_away": 5.10,
            "over_8_5_corners": 1.45, "under_8_5_corners": 2.70,
            "over_9_5_corners": 1.80, "under_9_5_corners": 2.00,
            "over_10_5_corners": 2.35, "under_10_5_corners": 1.60,
            "over_3_5_cards": 1.42, "under_3_5_cards": 2.80,
            "over_4_5_cards": 1.90, "under_4_5_cards": 1.90,
            "over_5_5_cards": 2.65, "under_5_5_cards": 1.48
        }
    }
]

model_config = load_model_config("models/model-v1.4.json")

all_results = []
all_candidates = []
all_evaluations = []

for m in matches_data:
    m_inp = dict(m)
    res = run_ensemble(m_inp, model_config)
    res["league"] = m["league"]
    res["odds_source"] = "The Odds API (Pinnacle/Betsson/Unibet)"
    all_results.append(res)
    for m_key, evl in res["evaluations"].items():
        full = dict(evl)
        full["match"] = res["match"]
        full["league"] = m["league"]
        full["home_team"] = m["home_team"]
        full["away_team"] = m["away_team"]
        all_evaluations.append(full)
        if evl.get("has_value"):
            all_candidates.append(full)

selected, excluded = select_portfolio(all_candidates, max_picks=6)

output_data = {
    "all_results": all_results,
    "all_candidates": all_candidates,
    "all_evaluations": all_evaluations,
    "selected": selected,
    "excluded": excluded
}

with open("scratch/results_03nov.json", "w", encoding="utf-8") as f:
    json.dump(output_data, f, indent=2, ensure_ascii=False)

print(f"Calculados {len(all_results)} partidos.")
print(f"Candidatos con value: {len(all_candidates)}")
print(f"Seleccionados: {len(selected)}")
for p in selected:
    print(f"PICK: {p['match']} - {p['market']} @ {p['odds']} (Prob: {p['model_prob']*100:.1f}%, EV: {p['ev_percent']:.1f}%, rEV: {p['robust_ev_percent']:.1f}%, Stake: {p['stake_recommended_units']}u)")
