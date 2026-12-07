"""
Illucidate - exploratory analysis of bacterial growth and luminescence curves.

Quick Start:
    >>> from illucidate import load_data, EarlyDetectionAnalyzer
    >>> dataset = load_data('growth_curves.xlsx')
    >>> analyzer = EarlyDetectionAnalyzer(dataset.to_analyzer_format())
"""

__version__ = '0.1.0'

from .adapters import load_data, GrowthCurveDataset
from .core import EarlyDetectionAnalyzer

__all__ = ['load_data', 'GrowthCurveDataset', 'EarlyDetectionAnalyzer']
