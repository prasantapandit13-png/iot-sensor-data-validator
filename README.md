# IoT Sensor Data Validator

A beginner-friendly Python command-line project that simulates a temperature sensor stream, validates measurements in Kelvin, and summarizes accepted and rejected readings.

## Features

- Generates simulated temperature readings, including intentionally anomalous values.
- Accepts numeric readings from 0 to 500 K, inclusive.
- Rejects negative temperatures, values exceeding the configured sensor limit, non-numeric values, NaN and infinity.
- Displays the result of each reading in the terminal.
- Produces a summary with accepted/rejected counts, average valid temperature, clean readings and rejection reasons.

## Requirements

- Python 3
- No third-party packages required (uses the standard library).

## How to run

Download or clone this repository and open a terminal in the project folder.

```bash
python iot_sensor_data_validator.py
```

Enter a positive whole number when asked how many readings should be generated. The program prints the sensor stream and final validation report. On systems where Python 3 is invoked with `python3`, use that command instead.

## Project structure

- `iot_sensor_data_validator.py` — sensor simulation, validation logic, and command-line reporting.
- `README.md` — setup and usage instructions.
- `.gitignore` — excludes Python-generated files.

## Validation examples

| Input (K) | Result |
| --- | --- |
| 298.15 | Accepted |
| 0 | Accepted |
| 500 | Accepted |
| -25 | Rejected: below absolute zero |
| 650 | Rejected: above configured sensor limit |

The upper limit can be adjusted through `MAX_VALID_KELVIN` to match a sensor's specifications.

## Learning objectives

Practice Python functions, conditional statements, loops, lists, exception handling, random generation, and basic data validation.

**Scope:** This is a simulation for learning purposes; it does not connect to physical IoT hardware.
