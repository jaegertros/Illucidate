"""
Compare pure and mixed wells on the example plate.

Run from the repository root:  python examples/mixed_culture_check.py
"""

from pathlib import Path

from illucidate import load_data

DATA = Path(__file__).parent / 'data'
GROUPS = {
    'NanoLuc strain only': [f'F{c}' for c in range(7, 12)],
    '75% NanoLuc, 25% lux': [f'G{c}' for c in range(2, 7)],
    '25% NanoLuc, 75% lux': [f'G{c}' for c in range(7, 12)],
    'lux strain only': [f'E{c}' for c in range(7, 12)],
}


def light_by_group(hours=3):
    """Return {group: luminescence of each well} at the reading nearest `hours`."""
    dataset = load_data(DATA / 'PBSouter_20260216_021203_list.xlsx')
    result = {}
    for group, wells in GROUPS.items():
        result[group] = []
        for well in wells:
            df = dataset.get_sample(f'{well}_LUM-Kinetics')
            nearest = (df['time'].astype(float) - hours * 3600).abs().idxmin()
            result[group].append(float(df.loc[nearest, 'value']))
    return result


if __name__ == '__main__':
    for group, values in light_by_group().items():
        mean = sum(values) / len(values)
        print(f'{group:22s} mean {mean:>9,.0f}   range {min(values):,.0f} to {max(values):,.0f}')
