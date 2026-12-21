"""
IoT Sensor Data Validator
-------------------------
A beginner-friendly Python project that simulates a continuous temperature
sensor stream and filters invalid/anomalous readings.

Concepts used:
- while loop
- if / elif / else conditional statements
- functions
- random number generation
- lists and exception handling
"""

import random
import time

# Sensor validation limits (Kelvin).
# Change MAX_VALID_KELVIN according to the real sensor's specifications.
MIN_VALID_KELVIN = 0.0
MAX_VALID_KELVIN = 500.0


def generate_sensor_reading():
    """Generate one simulated temperature reading in Kelvin.

    Most readings are normal. A few deliberately unusual readings are
    included to demonstrate the validator.
    """
    if random.random() < 0.20:
        # Deliberately generate an anomalous value for testing.
        return random.choice([-25.0, -1.0, 650.0, 999.0])
    return round(random.uniform(250.0, 350.0), 2)


def validate_temperature(value):
    """Return (is_valid, reason) for a temperature reading."""
    if not isinstance(value, (int, float)):
        return False, "Not a numeric value"

    if value != value:  # NaN check
        return False, "Not a valid number (NaN)"

    if value == float("inf") or value == float("-inf"):
        return False, "Infinite value"

    if value < MIN_VALID_KELVIN:
        return False, "Below 0 K (physically invalid)"

    if value > MAX_VALID_KELVIN:
        return False, f"Above the sensor limit of {MAX_VALID_KELVIN:.1f} K"

    return True, "Valid reading"


def run_validator():
    print("=" * 58)
    print("             IoT SENSOR DATA VALIDATOR")
    print("=" * 58)
    print("This program simulates a temperature sensor stream.")
    print(f"Accepted range: {MIN_VALID_KELVIN:.1f} K to "
          f"{MAX_VALID_KELVIN:.1f} K")
    print()

    while True:
        try:
            total_readings = int(input("How many sensor readings should be generated? "))
            if total_readings <= 0:
                print("Please enter a number greater than zero.")
                continue
            break
        except ValueError:
            print("Invalid input. Enter a whole number, such as 10.")

    valid_readings = []
    rejected_readings = []
    reading_count = 0

    print("\nStarting sensor stream...\n")

    # Loop through the simulated continuous stream.
    while reading_count < total_readings:
        reading_count += 1
        temperature = generate_sensor_reading()
        is_valid, reason = validate_temperature(temperature)

        if is_valid:
            valid_readings.append(temperature)
            print(f"Reading {reading_count:02}: {temperature:7.2f} K  -> ACCEPTED")
        else:
            rejected_readings.append((temperature, reason))
            print(f"Reading {reading_count:02}: {temperature:7.2f} K  -> REJECTED ({reason})")

        # Small pause to make the stream look like live sensor data.
        time.sleep(0.25)

    print("\n" + "=" * 58)
    print("                    FINAL REPORT")
    print("=" * 58)
    print(f"Total readings received : {reading_count}")
    print(f"Valid readings          : {len(valid_readings)}")
    print(f"Rejected readings       : {len(rejected_readings)}")

    if valid_readings:
        average = sum(valid_readings) / len(valid_readings)
        print(f"Average valid temperature: {average:.2f} K")
        print("\nClean output stream (valid readings only):")
        print(valid_readings)
    else:
        print("\nNo valid temperature readings were received.")

    if rejected_readings:
        print("\nRejected data:")
        for value, reason in rejected_readings:
            print(f"- {value:.2f} K: {reason}")

    print("\nValidation completed successfully.")


if __name__ == "__main__":
    run_validator()
