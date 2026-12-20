from pathlib import Path
import numpy as np
import pandas as pd

# Drafted with AI assistance; manually verified for data hygiene and statistical logic.


def build_raw_records() -> list[dict]:
    """Return raw FotMob team observations for Allsvenskan seasons 2020-2026."""
    raw_by_season: dict[str, dict[str, tuple[int, int]]] = {
        "2020": {
            "Malmö FF": (865, 64),
            "Elfsborg": (781, 49),
            "Hammarby": (765, 47),
            "IFK Norrköping": (748, 60),
            "Djurgården": (746, 48),
            "Häcken": (716, 45),
            "Sirius": (664, 43),
            "Falkenbergs FF": (623, 33),
            "Mjällby": (605, 48),
            "Kalmar FF": (601, 30),
            "IFK Göteborg": (597, 35),
            "Varbergs BoIS FC": (593, 45),
            "Helsingborg": (592, 33),
            "AIK": (584, 30),
            "Örebro": (517, 37),
            "Östersunds FK": (483, 27),
        },
        "2021": {
            "Hammarby": (956, 54),
            "Malmö FF": (945, 58),
            "Djurgården": (805, 46),
            "Halmstads BK": (753, 21),
            "Elfsborg": (752, 51),
            "AIK": (719, 45),
            "Kalmar FF": (717, 41),
            "IFK Göteborg": (700, 42),
            "Häcken": (683, 46),
            "Mjällby": (683, 34),
            "Degerfors": (680, 34),
            "IFK Norrköping": (675, 45),
            "Sirius": (577, 39),
            "Varbergs BoIS FC": (555, 35),
            "Örebro": (519, 23),
            "Östersunds FK": (402, 24),
        },
        "2022": {
            "Malmö FF": (977, 44),
            "Häcken": (945, 69),
            "Elfsborg": (885, 55),
            "AIK": (869, 45),
            "Hammarby": (861, 60),
            "Djurgården": (826, 55),
            "Kalmar FF": (789, 41),
            "IFK Göteborg": (734, 42),
            "Mjällby": (681, 33),
            "IFK Norrköping": (654, 40),
            "Helsingborg": (634, 22),
            "IFK Värnamo": (622, 34),
            "Varbergs BoIS FC": (614, 31),
            "Degerfors": (607, 32),
            "Sirius": (562, 31),
            "GIF Sundsvall": (437, 28),
        },
        "2023": {
            "Malmö FF": (1026, 62),
            "Häcken": (997, 69),
            "Elfsborg": (901, 59),
            "Djurgården": (836, 41),
            "AIK": (808, 34),
            "Sirius": (702, 51),
            "IFK Göteborg": (701, 33),
            "Brommapojkarna": (698, 40),
            "IFK Värnamo": (664, 37),
            "Hammarby": (663, 41),
            "Mjällby": (654, 32),
            "Degerfors": (638, 30),
            "Varbergs BoIS FC": (619, 26),
            "Kalmar FF": (568, 35),
            "IFK Norrköping": (565, 45),
            "Halmstads BK": (552, 30),
        },
        "2024": {
            "Malmö FF": (1073, 67),
            "Häcken": (903, 54),
            "Västerås SK": (851, 26),
            "IFK Göteborg": (781, 33),
            "Elfsborg": (766, 52),
            "Djurgården": (746, 45),
            "AIK": (737, 46),
            "GAIS": (731, 36),
            "Mjällby": (725, 44),
            "Brommapojkarna": (701, 46),
            "Hammarby": (686, 48),
            "Sirius": (673, 47),
            "IFK Värnamo": (652, 30),
            "IFK Norrköping": (597, 36),
            "Kalmar FF": (591, 38),
            "Halmstads BK": (446, 32),
        },
        "2025": {
            "Malmö FF": (1029, 46),
            "Hammarby": (999, 60),
            "Mjällby": (885, 57),
            "Häcken": (881, 42),
            "Djurgården": (846, 52),
            "Sirius": (813, 53),
            "GAIS": (798, 45),
            "Elfsborg": (785, 45),
            "IFK Göteborg": (760, 41),
            "AIK": (711, 40),
            "Degerfors": (694, 33),
            "Brommapojkarna": (693, 40),
            "IFK Norrköping": (620, 40),
            "IFK Värnamo": (619, 36),
            "Halmstads BK": (555, 24),
            "Östers IF": (539, 29),
        },
        "2026": {
            "Hammarby": (1079, 63),
            "Malmö FF": (892, 44),
            "IFK Göteborg": (881, 37),
            "GAIS": (870, 40),
            "Sirius": (860, 60),
            "Djurgården": (837, 57),
            "Kalmar FF": (830, 31),
            "Elfsborg": (788, 44),
            "Häcken": (780, 52),
            "AIK": (750, 46),
            "Brommapojkarna": (749, 40),
            "Mjällby": (716, 32),
            "Örgryte": (651, 38),
            "Västerås SK": (630, 42),
            "Degerfors": (623, 23),
            "Halmstads BK": (618, 25),
        },
    }

    team_name_map = {
        "BK Häcken": "Häcken",
        "Hacken": "Häcken",
        "Malmo FF": "Malmö FF",
        "IFK Goteborg": "IFK Göteborg",
        "IFK Norrkoping": "IFK Norrköping",
        "IFK Varnamo": "IFK Värnamo",
        "Djurgardens IF": "Djurgården",
        "Vasteras SK": "Västerås SK",
        "Orgryte": "Örgryte",
        "Orebro": "Örebro",
        "Osters IF": "Östers IF",
        "Ostersunds FK": "Östersunds FK",
    }

    records: list[dict] = []
    for season, teams in raw_by_season.items():
        n_teams = len(teams)
        for team_raw, (touches, goals) in teams.items():
            team_clean = team_name_map.get(team_raw.strip(), team_raw.strip())
            records.append(
                {
                    "season": season,
                    "team_name": team_clean,
                    "matches_played": 30,
                    "n_teams": n_teams,
                    "touches_opp_box": touches,
                    "goals_for": goals,
                }
            )
    return records


def validate_raw_df(df: pd.DataFrame) -> None:
    """Basic sanity checks before feature engineering."""
    if df.duplicated(subset=["season", "team_name"]).any():
        raise ValueError("Duplicate (season, team_name) rows found.")
    if (df["matches_played"] <= 0).any():
        raise ValueError("matches_played must be positive.")


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add per-match metrics, season baselines, efficiency ratios, and OLS residuals."""
    validate_raw_df(df)
    out = df.copy()
    out["touches_opp_box_pm"] = out["touches_opp_box"] / out["matches_played"]
    out["goals_for_pm"] = out["goals_for"] / out["matches_played"]
    out["touches_per_goal"] = np.where(
        out["goals_for"] > 0,
        out["touches_opp_box"] / out["goals_for"],
        np.nan,
    )
    out["goals_per_100_box_touches"] = np.where(
        out["touches_opp_box"] > 0,
        (out["goals_for"] / out["touches_opp_box"]) * 100.0,
        np.nan,
    )

    out["season_mean_touches_pm"] = out.groupby("season")["touches_opp_box_pm"].transform("mean")
    out["season_mean_goals_pm"] = out.groupby("season")["goals_for_pm"].transform("mean")

    out["diff_touches_from_season_mean"] = (
        out["touches_opp_box_pm"] - out["season_mean_touches_pm"]
    )
    out["diff_goals_from_season_mean"] = (
        out["goals_for_pm"] - out["season_mean_goals_pm"]
    )

    out["ratio_touches_to_season_mean"] = (
        out["touches_opp_box_pm"] / out["season_mean_touches_pm"]
    )
    out["ratio_goals_to_season_mean"] = (
        out["goals_for_pm"] / out["season_mean_goals_pm"]
    )

    out["touches_season_rank"] = (
        out.groupby("season")["touches_opp_box"].rank(ascending=False, method="min").astype(int)
    )
    out["goals_season_rank"] = (
        out.groupby("season")["goals_for"].rank(ascending=False, method="min").astype(int)
    )

    # Pooled OLS regression across all seasons (not event-level xG)
    slope, intercept = np.polyfit(out["touches_opp_box_pm"], out["goals_for_pm"], deg=1)
    out["expected_goals_pm_ols"] = intercept + slope * out["touches_opp_box_pm"]
    out["goals_residual_pm"] = out["goals_for_pm"] - out["expected_goals_pm_ols"]
    out["goals_residual_total"] = out["goals_residual_pm"] * out["matches_played"]

    # Assign 4-quadrant profile relative to season averages
    high_touches = out["diff_touches_from_season_mean"] >= 0
    high_goals = out["diff_goals_from_season_mean"] >= 0
    out["profile_quadrant"] = np.select(
        [
            high_touches & high_goals,
            high_touches & ~high_goals,
            ~high_touches & high_goals,
            ~high_touches & ~high_goals,
        ],
        [
            "High Box Volume & High Goals",
            "High Box Volume & Low Goals",
            "Low Box Volume & High Goals",
            "Low Box Volume & Low Goals",
        ],
        default="Unclassified",
    )

    return out.sort_values(["season", "touches_season_rank", "team_name"]).reset_index(drop=True)


def print_summary(df: pd.DataFrame) -> None:
    """Print dataset validation and correlation summary."""
    pearson_r = df["touches_opp_box_pm"].corr(df["goals_for_pm"], method="pearson")
    spearman_rho = df["touches_opp_box_pm"].corr(df["goals_for_pm"], method="spearman")
    r_squared = pearson_r ** 2

    print(f"Total rows: {len(df)} (expected 112)")
    print(f"Seasons covered: {sorted(df['season'].unique())}")
    print(f"Pearson r (touches_pm vs goals_pm): {pearson_r:.4f} (R^2 = {r_squared:.4f})")
    print(f"Spearman rho (touches_pm vs goals_pm): {spearman_rho:.4f}")

    top_over = df.nlargest(5, "goals_residual_total")[
        ["season", "team_name", "touches_opp_box", "goals_for", "goals_residual_total"]
    ]
    top_under = df.nsmallest(5, "goals_residual_total")[
        ["season", "team_name", "touches_opp_box", "goals_for", "goals_residual_total"]
    ]
    print("\nTop 5 over-performers vs box-touches regression (total goals residual):")
    print(top_over.to_string(index=False))
    print("\nTop 5 under-performers vs box-touches regression (total goals residual):")
    print(top_under.to_string(index=False))


def main() -> None:
    output_dir = Path(__file__).resolve().parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    raw_df = pd.DataFrame(build_raw_records())
    raw_df.to_csv(output_dir / "allsvenskan_box_touches_goals_20_26_raw.csv", index=False, encoding="utf-8-sig")

    ready_df = engineer_features(raw_df)
    ready_df.to_csv(output_dir / "allsvenskan_box_touches_goals_20_26_ready.csv", index=False, encoding="utf-8-sig")

    print_summary(ready_df)


if __name__ == "__main__":
    main()
