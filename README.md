# thermal-zones

Convert Linux thermal zone readings from millidegrees to Celsius and Fahrenheit.

Pipe `cat /sys/class/thermal/thermal_zone*/temp` or add a sensor label before each reading.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 thermal-zones.py < example.txt
```

```text
CPU 47.2 C / 117.0 F
GPU 51.0 C / 123.8 F
```

Replace example.txt with your own input or pipe text to the script.

## JSON Lines

Write sensor temperatures as newline-delimited JSON for use in scripts. The default text output stays unchanged.

```sh
python3 thermal-zones.py --jsonl < example.txt
```

First output record

```json
{"sensor": "CPU", "celsius": 47.25}
```

## Test

Run `python3 test_cli.py` to check the command line examples.
