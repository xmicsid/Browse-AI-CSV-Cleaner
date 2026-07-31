# Browse-AI-CSV-Cleaner

A ~55-line Streamlit utility that normalizes raw [Browse AI](https://www.browse.ai/) scrape
exports into a shape Power BI can read. Upload a CSV, get a cleaned CSV.

Built during my data analytics internship at [Global Experience Specialists](https://www.ges.com/).

## What it does

`clean_browseai.py` takes the raw export and:

- drops rows missing an event name, URL, location, or date
- splits Browse AI's single newline-separated `CityState` field into `City` and `State`
- normalizes `Date` to a consistent `05-Sep` day-month format
- emits a fixed six-column layout, with an empty `Industry` column to be tagged afterwards

`app.py` is the drag-and-drop wrapper around it: upload, preview the result, download.

`All Public Event Data.xlsx` is the cleaned and tagged output from a real run — 772 public
trade-show listings scraped from eventsinamerica.com.

## Run it

```bash
pip install streamlit pandas
streamlit run app.py
```

## Where it fits — and why it was replaced

This was the **first attempt** at the ingest stage of the
[GES market-intelligence pipeline](https://github.com/mekyle-s/TradeShow-Calendar-Cleaner).
It did its job: Browse AI scraped eventsinamerica.com, this cleaned the export, and the result
went into Power BI.

The problem was the source, not the tool. Those listings carry no exhibitor or attendee counts,
which meant the dashboard could show *where* events were but had no basis on which to rank them
— and ranking was the whole point. So I went looking for a source that published those numbers,
found thetradeshowcalendar.com, and rebuilt ingest around it.

**[TradeShow-Calendar-Cleaner](https://github.com/mekyle-s/TradeShow-Calendar-Cleaner)** is the
replacement and the one to read — it's what feeds the final dashboard. This repo is kept public
because the reasoning that led from one to the other is the more useful part.

## Limitations

- The date format keeps only day and month; **the year is dropped**, and any value that doesn't
  match the expected format is passed through untouched.
- `Industry` is emitted empty and was tagged by hand.
- Column names are hardcoded to Browse AI's export shape.
- No tests, no requirements file — it was an internal one-off.
