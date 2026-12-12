# RailFlow | Railcar Productivity Analytics

Independent portfolio prototype using entirely synthetic railcar data; not affiliated with CN or connected to production systems.

## Dashboard walkthrough

![Animated RailFlow KPI walkthrough](railflow-demo.gif)

The animation illustrates the dashboard's deterministic sample data and terminal/ownership filtering. It is an animated visualization, not a screen recording.

## Interactive demo
[Open the interactive HTML dashboard source / download](demo.html). Download the file and open it in any modern browser; no installation or server is required. GitHub displays source rather than executing HTML. A hosted Pages deployment is not configured.

## Business problem
Consolidate fleet ownership, daily utilization and equipment rental records into consistent operational KPIs. Filter by terminal and ownership to investigate idle equipment and rental exposure.

## Run the reporting pipeline
```bash
python pipeline.py
python -m unittest -v test_pipeline
```
Python 3.10+; standard library only. The pipeline creates source CSV files, a SQLite database, and a Power BI-ready fact extract under `output/`. See [Power BI implementation and user guide](POWER_BI.md).

## KPI definitions
- Utilization: productive car-days / observed car-days.
- Idle rate: idle car-days / observed car-days (maintenance remains separate).
- Rental expense: sum of daily lease charges, including idle days.
- Idle rental exposure: rental charges on idle days (not guaranteed savings).

Scope: 120 fictional cars, 30 days, four terminals, 3,600 car-days. Rates and statuses are simulated, not actual railway operating standards. Power BI instructions and DAX are supplied, but a native PBIX is not included.
