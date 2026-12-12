# Power BI implementation and handoff
1. Run python pipeline.py. In Power BI Desktop, Get Data > Text/CSV > output/fact_car_day.csv. Name the table Fact.
2. Set date to Date, rental_expense and idle_rental_exposure to whole number. Confirm 3,600 rows and 120 distinct cars.
3. Create these measures (one at a time):
```dax
Car Days = COUNTROWS(Fact)
Productive Days = CALCULATE([Car Days], Fact[status] = "Productive")
Utilization = DIVIDE([Productive Days], [Car Days])
Idle Days = CALCULATE([Car Days], Fact[status] = "Idle")
Idle Rate = DIVIDE([Idle Days], [Car Days])
Rental Expense = SUM(Fact[rental_expense])
Idle Rental Exposure = SUM(Fact[idle_rental_exposure])
```
4. Add KPI cards for utilization, idle rate, rental expense and idle exposure. Format rates as percentages and costs as CAD. Add terminal and ownership slicers, a daily utilization line and terminal cost bar chart. Refresh after regenerating the CSV. Clear slicers to reconcile totals.
5. Publish only to an approved workspace if authorized. Use an approved SharePoint library as a future managed source, with appropriate permissions and refresh ownership. No live SharePoint/SAP integration is implemented.

## Stakeholder requirements (hypothetical)
| Stakeholder | Need | Acceptance check |
|---|---|---|
| Network operations | Utilization and idle trends | Terminal filters reconcile to source |
| Equipment finance | Rental cost and idle exposure | Totals reconcile to lease-day charges |
| Reporting team | Repeatable refresh | Same input gives same output |
| Dashboard users | Clear definitions | Users can filter, reset and interpret KPIs |
## Maintenance and training
Run the pipeline and tests; check source counts and duplicates; refresh; reconcile totals; record refresh date and any exceptions. Demonstrate slicers and explain that idle rental exposure is not a savings forecast. Escalate missing or inconsistent source records to data owners. The pipeline uses generated inputs, not production data. Native Power BI report construction and validation remain user steps.
