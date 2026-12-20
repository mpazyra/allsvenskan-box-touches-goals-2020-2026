USE AllsvenskanScouting;
GO

-- Inspect individual club-season rows instead of season averages
SELECT TOP 20
    season,
    team_name,
    touches_opp_box,
    goals_for,
    touches_opp_box_pm,
    goals_for_pm,
    goals_residual_total
FROM dbo.vw_allsvenskan_box_touches_analysis
ORDER BY season DESC, touches_opp_box DESC;
