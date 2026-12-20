-- View: dbo.vw_allsvenskan_box_touches_analysis
-- Source table: dbo.allsvenskan_box_touches_goals_20_26 (produced by python/build_allsvenskan_dataset.py)

CREATE OR ALTER VIEW dbo.vw_allsvenskan_box_touches_analysis AS
SELECT
    season,
    team_name,
    matches_played,
    n_teams,
    touches_opp_box,
    goals_for,
    touches_opp_box_pm,
    goals_for_pm,
    touches_per_goal,
    goals_per_100_box_touches,
    season_mean_touches_pm,
    season_mean_goals_pm,
    diff_touches_from_season_mean,
    diff_goals_from_season_mean,
    ratio_touches_to_season_mean,
    ratio_goals_to_season_mean,
    touches_season_rank,
    goals_season_rank,
    (touches_season_rank - goals_season_rank) AS rank_diff_touches_minus_goals,
    expected_goals_pm_ols,
    goals_residual_pm,
    goals_residual_total,
    profile_quadrant,
    CASE profile_quadrant
        WHEN 'High Box Volume & High Goals' THEN 1
        WHEN 'Low Box Volume & High Goals'  THEN 2
        WHEN 'High Box Volume & Low Goals'  THEN 3
        WHEN 'Low Box Volume & Low Goals'   THEN 4
        ELSE 5
    END AS profile_quadrant_order,
    CASE
        WHEN goals_residual_total >= 5.0  THEN 'Strong Over-Performer'
        WHEN goals_residual_total <= -5.0 THEN 'Strong Under-Performer'
        ELSE 'Near Expected'
    END AS finishing_vs_model_band
FROM dbo.allsvenskan_box_touches_goals_20_26;
