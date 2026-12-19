#!/usr/bin/env python3
"""Convert Linux thermal zone readings from millidegrees to Celsius and Fahrenheit"""
import sys
for row in sys.stdin:
    if not row.strip():
        continue
    fields = row.rsplit(maxsplit=1)
    c = int(fields[-1])/1000
    label = fields[0] if len(fields)==2 else 'sensor'
    print(f'{label} {c:.1f} C / {c*1.8+32:.1f} F')
