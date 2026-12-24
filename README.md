# Python for Data Analysis Quick Reference Handbook

Mohamed Farouk · Python Quick Reference Series · Volume 03 · English paperback

Choose **Code → Download ZIP** and extract the files. Match a printed page with a script in [index.csv](index.csv). For example, [page 37](ch08/ex_08_01.py) reproduces the jump from $102 to $132. The other two examples in Chapter 8 check the keys and recover the correct $82 net.

## Run in a clean folder

Tested on Linux with CPython 3.13.5. Open a terminal in the folder containing report.py. On Windows use py -3.13 to create the environment and .venv\Scripts\activate.bat in Command Prompt instead of the source line.

    python3.13 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python ch08/ex_08_01.py
    python run_all.py
    python -m pytest -q test_report.py
    python report.py

Installation needs an internet connection or a local wheel collection. All examples run offline after setup. Keep assertions enabled. The chart examples close figures after checking them. To inspect a plot interactively insert plt.show() before plt.close(fig) in a local copy.

## What to check

- Each of the 48 scripts starts from its own small data set. run_all.py executes each in a separate temporary directory and checks expected.json. The failed join on page 37 is an intentional demonstration.
- The 30 tests exercise the complete report including malformed data, duplicate events, a new product leader, a month boundary and spreadsheet round trips.
- report.py reads the fictional sales.csv and returns.csv beside the script. It writes output/report.xlsx, output/lines.csv and output/rates.png relative to the working directory. Rerunning replaces these outputs. Work in a fresh directory and use only the supplied study data.
- Amounts in the project files are integer US cents. Dates are UTC, with an exclusive stop of March 1, 2026. Assume all feeds complete, one currency and full unit refunds at the original price. No tax, shipping, fees, voids or discounts. Positive amounts and quantities have one to six digits. No more than one million records per input within the reporting window. A validation failure stops export. Discard stale outputs after any error.
- Confirm 10200 gross, 2000 refunded and 8200 net. Activity by month is 9200 and −1000. Unit return rate is 2/9. Try changing the second return to L3 in a separate copy and compare product ranks. Restore the original data before testing.

See [LICENSE.md](LICENSE.md) for use, attribution and redistribution terms.
