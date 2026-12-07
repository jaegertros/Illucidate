"""Check that the example plate loads, analyzes, and keeps its known ordering."""

import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / 'examples'))

from illucidate import EarlyDetectionAnalyzer, load_data
from mixed_culture_check import light_by_group

DATA = ROOT / 'examples' / 'data'


def load_plate():
    return load_data(
        DATA / 'PBSouter_20260216_021203_list.xlsx',
        layout_file=DATA / '96WellPlateMap_PBSouter_20260216_021203.xlsx',
    )


def test_layout_lines_up_with_wells():
    layout = load_plate().metadata['layout']
    assert 'PBS' in layout['A1']
    assert 'LB' in layout['B2']
    assert layout['G2'].startswith('180') and layout['G7'].startswith('60')


def test_analyzer_runs_on_loaded_plate():
    labels = {f'G{c}': '75:25' for c in range(2, 7)}
    labels.update({f'G{c}': '25:75' for c in range(7, 12)})
    analyzer = EarlyDetectionAnalyzer(load_plate().to_analyzer_format(), labels, verbose=False)
    results = analyzer.analyze()
    assert len(results['features']) == 96
    assert results['early_divergence']


def test_repeated_measurement_names_are_kept():
    dataset = load_data(DATA / 'testestestest_20260222_234324_list.xlsx')
    assert len(set(dataset.metadata['measurement_types'].values())) == 5


def test_light_follows_mix_ratio():
    groups = list(light_by_group().values())
    for lower, higher in zip(groups, groups[1:]):
        assert max(lower) < min(higher)
