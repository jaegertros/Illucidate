<p align="center">
  <img src="assets/illucidate_logo2.svg" alt="Illucidate logo" width="400"/>
</p>

# Illucidate

**Looking for early signals in bacterial growth and light curves**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Status: exploratory](https://img.shields.io/badge/status-exploratory-orange.svg)](#limits)

Illucidate is an open-source Python project that grew out of my graduate work at Purdue University on detecting *E. coli* O157:H7 with light-producing reporters. The name combines *illuminate* and *elucidate*.

**This is exploratory research.** The idea is mostly theoretical so far, with one early test behind it. I would like to take it further.

## The idea

A plate reader can record how cloudy a culture gets (OD600) and how much light it gives off, every few minutes for hours. That record is usually reduced to one number, such as the time a signal crosses a threshold.

Illucidate keeps the whole curve and asks two questions:

1. Do the shape, timing and ratio of these signals separate samples earlier than a single threshold does?
2. Can the curves show what is in a mixed culture without physically separating it?

## Early result: mixed cultures

One plate in this repository has two *E. coli* O157:H7 reporter strains, one carrying NanoLuc and one carrying lux, grown alone and mixed at two ratios. After about 3 hours, the light signal followed the mix:

| Wells (5 each) | Mean light signal (counts) | Range |
|---|---|---|
| NanoLuc strain only | 5,648 | 3,684 to 9,360 |
| 75% NanoLuc, 25% lux | 42,804 | 38,600 to 45,368 |
| 25% NanoLuc, 75% lux | 95,361 | 87,431 to 102,329 |
| lux strain only | 130,913 | 114,739 to 141,542 |

The four groups did not overlap at that reading. This suggests that mixed cultures can be told apart from plate-reader data. It does not yet show that the makeup of an unknown mixture can be measured.

To reproduce the table, install Illucidate (below) and run `python examples/mixed_culture_check.py`.

## What works now

- Loads kinetic "list" exports from a Victor Nivo plate reader, with an optional plate map
- Loads Excel workbooks that have one sample per sheet
- Calculates features for each well: early slopes, growth rates, time to rise above baseline, curve shape, and ratios between signals
- Ranks the early features that differ most between two labeled groups

## Install

```bash
git clone https://github.com/jaegertros/illucidate.git
cd illucidate
pip install -e .
```

## Quick start

Run this from the repository folder. It compares the two mixtures on the example plate.

```python
from illucidate import load_data, EarlyDetectionAnalyzer

dataset = load_data(
    'examples/data/PBSouter_20260216_021203_list.xlsx',
    layout_file='examples/data/96WellPlateMap_PBSouter_20260216_021203.xlsx',
    measurement_names={'LUM-Kinetics': 'Luminescence', 'ABS (F)-Kinetics': 'OD600'},
)

labels = {f'G{c}': '75:25 mix' for c in range(2, 7)}
labels.update({f'G{c}': '25:75 mix' for c in range(7, 12)})

analyzer = EarlyDetectionAnalyzer(dataset.to_analyzer_format(), labels)
analyzer.analyze()
print(analyzer.generate_report())
```

## Limits

- The mixed-culture result comes from one plate, with five wells per group and two ratios.
- The two strains differ a lot in brightness, and that alone could explain the result. Strains with similar signals would be a harder test.
- The lux-only wells received water, while the NanoLuc and mixed wells received substrate.
- The analyzer tests many features without correcting for multiple comparisons, so treat its p-values as leads to follow up.
- It compares two groups at a time.

## Where I would like to take it

- Repeat the mixtures across more ratios, strains and plates, with matched controls
- Estimate the makeup of unknown mixtures from pure-culture references
- Test strains that look alike by brightness alone
- Compare against standard time-to-detection methods
- Support other plate readers

If you work on reporter phages, growth curves or food safety and want to compare notes or share data, please [open an issue](https://github.com/jaegertros/illucidate/issues) or email me.

## Contact

Caleb Waddell, cwaddell13@gmail.com

## License

[MIT](LICENSE)
