#!/usr/bin/env python3

from math import log as ln
from math import ceil
import sys
import argparse

DEFAULT_SAMPLE_RATE = 31250

def calc_df(sample_rate: int = DEFAULT_SAMPLE_RATE) -> float:
    # Size of the FFT buffer in bytes on SCARI
    FFT_LENGTH = 4096

    # Frequency delta in the linear region
    return sample_rate / FFT_LENGTH


def calc_pqram_info(
    sample_rate: int = DEFAULT_SAMPLE_RATE, pgram_bpo: float = None
) -> tuple[float, float, float, float]:
    if pgram_bpo is None:
        pgram_bpo = 48.0

    # Number of linear bands
    N = ceil(pgram_bpo / ln(2))

    df = calc_df(sample_rate)

    # First bin center frequency
    first_center = 2 * df

    # Linear cutoff frequency counting from zero
    # this is the highest linear frequency before going into the log domain
    cutoff = df * N

    return N, df, first_center, cutoff


def calc_dt(sample_rate: int = DEFAULT_SAMPLE_RATE, pgram_dt: float = None) -> float:
    if pgram_dt is None:
        pgram_dt = 1.0

    df = calc_df(sample_rate)
    quantized_dt = 0.5 / df

    # Calculate the nearest quantized time delta
    return round(pgram_dt / quantized_dt) * quantized_dt

parser = argparse.ArgumentParser()
parser.add_argument('--fs', default=31250.0, type=float, help='Sample rate in samples per second')
parser.add_argument('--bpo', default=48.0, type=float, help='Bins per octave in the log-spaced region')
parser.add_argument('--dt', default=1.0, type=float, help='Desired output rate in seconds')
a = parser.parse_args()
sample_rate, pgram_bpo, pgram_dt = a.fs, a.bpo, a.dt

print(calc_pqram_info(sample_rate, pgram_bpo))
print(calc_dt(sample_rate, pgram_dt))
