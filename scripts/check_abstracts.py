#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Kasidet Watthanaphonphairot
# SPDX-License-Identifier: Apache-2.0
"""Compare written numbers and common units in bilingual manuscript JSON offline.

Run from the skill root with python3 scripts/check_abstracts.py ../work/bilingual.json
Exit 1 lists differences to review, 2 indicates invalid input. Exit 0 is not
proof of equivalent meaning. Do not use this to certify evidence or wording.
"""
import argparse
from collections import Counter
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import re

# Match exact unit symbols. Case matters for prefixes. Do not convert units.
# The optional Thai vocabulary is data shared with the Word helper.
TH = json.loads((Path(__file__).resolve().parents[1] / 'assets' / 'locale-th.json').read_text(encoding='utf-8'))
UNITS = {
    'ms': 'millisecond milliseconds', 'µs': 'μs us microsecond microseconds', 's': 'sec secs second seconds',
    'min': 'minute minutes', 'h': 'hr hrs hour hours', 'Hz': '',
    'kHz': '', 'g': 'gram grams', 'kg': 'kilogram kilograms',
    'mm': '', 'cm': '', 'm': '',
    'km': '', 'mm²': 'mm^2', 'cm²': 'cm^2',
    'm²': 'm^2', 'm/s²': 'm/s^2', 'mm/s²': 'mm/s^2',
    'Pa': 'pascal pascals', 'kPa': '', 'MPa': '',
    'bar': 'bars', 'mbar': '', 'psi': '',
    'N': 'newton newtons', 'kN': '', 'mm/s': '',
    'm/s': '', 'm/min': '', 'km/h': '',
    'rpm': '', 'V': '', 'mV': '',
    'A': '', 'mA': '', 'W': '',
    'kW': '', 'mW': '', 'MW': '',
    'kWh': '', '°C': '℃', '%': 'percent',
    'pp': '',
}
ALIASES = {unit: unit for unit in UNITS}
for unit, names in UNITS.items():
    for term in names.split() + TH['unit_names'].get(unit, '').split():
        ALIASES[term] = unit
RATE = re.escape(TH['rate_prefix']) + '(?:' + '|'.join(map(re.escape, TH['time_units'])) + ')'
SUFFIX = re.compile(r'\s*(' + '|'.join(map(re.escape, sorted(ALIASES, key=len, reverse=True))) +
                    r')(?![a-zA-Z/^²³]|' + RATE + ')')
NUMBER = re.compile(r'[+-]?(?:(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?|\.\d+)(?:[eE][+-]?\d+)?')


def quantities(text):
    text = text.replace('−','-').replace('\u200b','').replace('percentage points','pp').replace('percentage point','pp')
    text = re.sub(r'(?<=\d)\s*[-–]\s*(?=\d)', ' ', text)
    counts = Counter()
    consumed = 0
    for match in NUMBER.finditer(text):
        if match.start() < consumed:
            continue
        number = Decimal(match.group().replace(',',''))
        unit = SUFFIX.match(text, match.end())
        label = ALIASES[unit[1]] if unit else ''
        if unit:
            consumed = unit.end()  # Skip the exponent digit in a matched unit such as m/s^2.
        if text[:match.start()].rstrip().endswith(TH['percent_prefix']):
            label = '%'
        counts[number, label] += 1
    return counts


def unique_fields(pairs):
    data = dict(pairs)
    if len(pairs) != len(data):
        raise ValueError('Duplicate JSON field')
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    path = parser.parse_args().input
    try:
        data = json.loads(path.read_text(encoding='utf-8-sig'), object_pairs_hook=unique_fields)
        if not isinstance(data, dict) or not all(isinstance(data.get(k), str) and data[k].strip()
                                                for k in ('abstract_th','abstract_en')):
            parser.error('Expected non-empty abstract_th and abstract_en strings.')
        th, en = (quantities(data[k]) for k in ('abstract_th','abstract_en'))
    except (OSError, ValueError, InvalidOperation):
        parser.error('Check the UTF-8 JSON file, field names and numeric notation.')
    if not th and not en:
        print('No numeric expressions detected. Review both texts manually.')
    elif th == en:
        print('Detected quantities match. Check groups, conditions, direction and meaning manually.')
    else:
        for side, extra in [('TH', th - en), ('EN', en - th)]:
            for (number, unit), count in sorted(extra.items()):
                display = unit.replace('²','^2').replace('µ','u').replace('°','deg')
                print(f'{side} unmatched: {number} {display} (x{count})')
        print('Review the source. Equivalent conversions and ranges may be flagged.')
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
