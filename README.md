# Allsvenskan: Box Touches to Goals (2020–2026)

League-wide attacking analysis examining how penalty-box touches relate to goals across Allsvenskan (2020–2026).

## Interactive Report Note
Static PNG images in this repository are reference snapshots from an interactive Power BI report ('.pbix'), supporting cross-filtering, tooltips, and drill-downs locally in Power BI Desktop.

## Project Overview & Observations
This project evaluates whether higher opposition penalty-box touch volume translates proportionally into goals across Allsvenskan (2020–2026, $n = 112$ club-seasons), pairing a pooled OLS baseline with season-relative profiling.

- **Volume vs. finishing are not interchangeable:** while box-touch volume sets a strong league-wide floor, residuals separate teams that sustain high-value entries from sides over- or under-performing their baseline.
- **Season context matters for scouting:** comparing clubs against seasonal averages and ranks prevents misreading single-year spikes or slumps.
- **Four attacking profiles: ** quadrant classification helps distinguish volume-driven attacks, clinical/low-volume finishers, high-volume/low-conversion teams, and low-output profiles.

## Slides Preview
![Slide 1](slide_01_project_overview.png.png)
![Slide 2](slide_02_box_touches&26goal_production.png)
![Slide 3](slide_03_finishing_efficiency_analysis.png)
![Slide 4](slide_04_goal_output_vs_expectation.png)
![Slide 5](slide_05_offensive_team_profiles.png)

## Pipeline & Notes
- Data script: 'python/build_allsvenskan_dataset.py' (drafted with AI assistance; manually verified for data hygiene and statistical logic).

## Data Attribution & Non-Commercial Use
- **Data source:** Match/season statistics belong to FotMob and are used solely as a reference source for analytical aggregation.
- **Scope:** Non-commercial portfolio and educational/scouting research project; not affiliated with or endorsed by FotMob or Swedish Professional Football (SEF / Allsvenskan).
