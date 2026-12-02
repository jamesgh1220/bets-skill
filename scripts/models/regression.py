def regression_expected_goals(xg_home_for: float, xg_home_against: float,
                              xg_away_for: float, xg_away_against: float,
                              league_avg_goals: float = 1.35, home_adv: float = 0.25,
                              home_away_split: bool = False) -> tuple:
    """Estimación de expectativas de gol (lambda) usando regresión de xG con ajuste de localía."""
    base_home = (xg_home_for + xg_away_against) / 2.0
    base_away = (xg_away_for + xg_home_against) / 2.0

    if not home_away_split:
        exp_goals_home = base_home + (home_adv / 2.0)
        exp_goals_away = base_away - (home_adv / 2.0)
    else:
        exp_goals_home = base_home
        exp_goals_away = base_away

    # Regresión suave hacia la media de la liga para evitar extremos en muestras pequeñas
    exp_goals_home = 0.90 * exp_goals_home + 0.10 * league_avg_goals
    exp_goals_away = 0.90 * exp_goals_away + 0.10 * league_avg_goals

    return min(4.5, max(0.2, exp_goals_home)), min(4.5, max(0.2, exp_goals_away))
