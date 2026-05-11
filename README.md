# Log Analyzer Plus

## Description
A Python-based automation tool designed to parse system log files. It identifies error messages using regular expressions and aggregates statistics into a structured CSV report.

## Features
* **Regex Parsing:** Extracts date, log level, and messages using named capture groups.
* **Data Aggregation:** Counts occurrences of unique error messages.
* **Automated Reporting:** Exports sorted data into `error_message.csv` for further analysis.

## Technologies Used
* **Python 3**
* **Regex (re module)**
* **CSV module**
* **Git/GitHub**

## How to use
1. Place your log file in the project directory as `syslog.log`.
2. Run the script: `python3 log_analysis.py`.
3. Check `error_message.csv` for the results.