#!/usr/bin/env python3
"""Convert Linux thermal zone readings from millidegrees to Celsius and Fahrenheit"""
import sys

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 thermal-zones.py < temperatures.txt")
    print(__doc__)
    print('Pipe cat /sys/class/thermal/thermal_zone*/temp or add a sensor label before each reading.')
    print('Example: python3 thermal-zones.py < example.txt')
    sys.exit(0)

for row in sys.stdin:
    if not row.strip():
        continue
    fields = row.rsplit(maxsplit=1)
    c = int(fields[-1])/1000
    label = fields[0] if len(fields)==2 else 'sensor'
    print(f'{label} {c:.1f} C / {c*1.8+32:.1f} F')
