# Lab 7 – Performance Testing with Apache JMeter

## Application under test
PyTodo Pro (Flask + SQLite), expected at `http://127.0.0.1:5000`.

## Included
- `jmeter/PyTodo_Load_Test.jmx` – parameterised JMeter plan.
- `scripts/run_load_test.bat` – 50-user baseline run.
- `scripts/run_stress_steps.bat` – stepped stress runs.
- `scripts/analyze_results.py` – summarises JTL CSV files and creates a latency/throughput chart.
- `results/` – destination for `.jtl` and HTML reports after real runs.
- `evidence/` – destination for actual screenshots and exported charts.

## Important status
The uploaded Lab 7 handout is the only Lab 7 source provided. The PyTodo Pro application/Student Kit was not attached, and Apache JMeter execution evidence is therefore not available in this package. The figures quoted in `Lab7_Report.pdf` are explicitly labelled as lecturer-provided reference figures, not results measured on the student's computer. Do not submit them as personal execution proof.

## Requirements
- Java 17+
- Apache JMeter 5.5
- PyTodo Pro running on port 5000
- Python 3.10+ for the analysis script
- `pip install pandas matplotlib`

## Test plan journey
1. POST `/api/register` – register one unique user per virtual user; expected 201.
2. GET `/` – open task-list page; expected 200 and page text `My Tasks`.
3. POST `/api/tasks` – create a uniquely named task; expected 201.
4. GET `/api/tasks` – retrieve tasks; expected 200.
A cookie manager preserves the session. A uniform random timer adds 1–3 seconds between the task-page, create-task and API-list actions.

## Baseline
50 users, 10-second ramp-up, 100-second scheduler duration, 1–3 seconds think time.

## Stress test
Run stepped user counts (5, 10, 25, 50, 100, 200, 400), zero think time, ramp-up at 5 users/second and 30 seconds at full load.

## Running
Open `jmeter/PyTodo_Load_Test.jmx` in JMeter GUI for design/debugging with 1–2 users only. Use non-GUI mode for real load:
`jmeter -n -t jmeter/PyTodo_Load_Test.jmx -l results/users_50.jtl -e -o results/report_50 -Jusers=50 -Jrampup=10 -Jduration=100 -Jthink=1000`

The test plan assumes the endpoints and JSON fields documented in the lecturer's handout. Confirm the actual PyTodo build supports them before running.
