# Mumbai ⇄ London Family Flight Tracker

A Streamlit decision-support app for a family trip from Mumbai (BOM) to London Heathrow (LHR): 2 adults and 1 child (Ryan, age 11), Economy, nonstop only.

## Dates
- Outbound options: Friday 11 December 2026 and Saturday 12 December 2026
- Return: Monday 4 January 2027

## Features
- **Flights:** outbound candidates, timetable references, return-flight candidates and fare status.
- **Price evidence:** five sources with clear limitations; calendar indicators are not represented as confirmed quotes.
- **Family cost calculator:** enter outbound and return fares for two adults and one child, plus additional family fees. Totals remain blank until fares are entered.
- **Before you book:** seven checks covering exact-date operation, a three-passenger quote, Ryan's age, baggage, airline comparison and payment conditions.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Open https://share.streamlit.io and sign in with GitHub.
2. Choose **New app**.
3. Select repository `sghatge/fligth-tracker`, branch `main`, and main file `app.py`.
4. Select **Deploy**.

## Important fare caveat
No exact-date, three-passenger, nonstop round-trip fare is confirmed in this tracker. Calendar prices and timetable references are evidence only. Confirm exact flights, passenger-specific fares, baggage, taxes and fare rules at airline checkout before booking.

The existing LICENSE file is retained.
