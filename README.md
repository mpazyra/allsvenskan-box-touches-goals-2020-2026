# Allsvenskan: Box Touches to Goals (2020–2026)
**Personal & portfolio use only.** Independent sports analytics project; no raw source datasets are redistributed in this repository, and the project is not affiliated with, endorsed by, or licensed from third-party data providers.
League-wide attacking analysis examining how penalty-box touches relate to goals across Allsvenskan (2020–2026).

## Interactive Report Note
Static PNG images in this repository are reference snapshots from an interactive Power BI report (`.pbix`), supporting cross-filtering, tooltips, and drill-downs locally in Power BI Desktop.

## Project Overview & Observations
This project evaluates whether higher opposition penalty-box touch volume translates proportionally into goals across Allsvenskan (2020–2026, $n = 112$ club-seasons), pairing a pooled OLS baseline with season-relative profiling.

- **Volume vs. finishing are not interchangeable:** while box-touch volume sets a strong league-wide floor, residuals separate teams that sustain high-value entries from sides over- or under-performing their baseline.
- **Season context matters for scouting:** comparing clubs against seasonal averages and ranks prevents misreading single-year spikes or slumps.
- **Four attacking profiles:** quadrant classification helps distinguish volume-driven attacks, clinical/low-volume finishers, high-volume/low-conversion teams, and low-output profiles.

## Slides Preview

### Slide 1 — Project Overview
![Slide 1](slide_01_project_overview.png.png)
- **Scope:** Frames the Allsvenskan 2020–2026 study (n = 112 club-seasons), FotMob source, and four scouting questions.
- **Takeaway:** Sets a clear baseline before comparing volume against finishing efficiency.

### Slide 2 — Box Touches & Goal Production
![Slide 2](slide_02_box_touches%26goal_production.png)
- **Scope:** Plots opposition box touches against goals scored across seasons.
- **Takeaway:** Confirms a strong positive association, while showing wide dispersion at similar touch volumes.
- **Interactivity (Power BI):** In the live `.pbix` report, the corner season tiles act as cross-filters so you can isolate individual seasons or compare subsets dynamically.

### Slide 3 — Finishing Efficiency
![Slide 3](slide_03_finishing_efficiency_analysis.png)
- **Scope:** Ranks club-seasons by goals per 100 box touches against the league average.
- **Takeaway:** Highlights how conversion rates swing sharply between top and bottom seasons, so raw volume alone misprices finishing.

### Slide 4 — Goal Output vs. Expectation
![Slide 4](slide_04_goal_output_vs_expectation.png)
- **Scope:** Computes pooled OLS residuals (actual minus expected goals from box-touch volume).
- **Takeaway:** Surfaces the biggest over- and under-performers as priority targets for video and context checks.

### Slide 5 — Offensive Team Profiles
![Slide 5](slide_05_offensive_team_profiles.png)
- **Scope:** Segments teams into four quadrants relative to seasonal averages.
- **Takeaway:** Separates sustainable high-volume attacks from clinical low-volume finishers and inefficient sides.

## Pipeline & Notes
- Data script: `python/build_allsvenskan_dataset.py` (drafted with AI assistance; manually verified for data hygiene and statistical logic).

## Data Attribution & Non-Commercial Use
- **Data source:** Match/season statistics belong to FotMob and are used solely as a reference source for analytical aggregation.
- **Scope:** Non-commercial portfolio and educational/scouting research project; not affiliated with or endorsed by FotMob or Swedish Professional Football (SEF / Allsvenskan).
