# PTP 2-Minute Timer

A simple terminal timer for the 2-minute observation period during **Pretask Safety Plan (PTP)** checks.

## Usage

```
python 2_minute_timer.py
```

No arguments, no dependencies beyond the Python standard library.

## What It Does

1. Prints the start time
2. Displays a live 50-character progress bar with percentage and countdown (`MM:SS`)
3. Prints the end time and actual elapsed seconds when complete
4. Emits a terminal bell (`\a`) on completion

**Example output:**

```
Starting 2-minute timer for PTP...
Timer started at: 07:42:15
[█████████████████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░] 42.0% | Time remaining: 01:09
```

## Requirements

- Python 3.x
- Terminal with Unicode support (for block characters `█` / `░`)
- Terminal bell support for the audio alert on completion (optional — timer still works without it)

## Notes

- The bell (`\a`) on completion may or may not produce sound depending on your terminal and system audio settings.
- Elapsed time is displayed at the end to confirm accuracy (should be ~120.0s).
