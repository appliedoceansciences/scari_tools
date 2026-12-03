#!/usr/bin/env python3

from math import log as ln
from math import ceil, log2
import argparse

# Size of the FFT buffer in bytes on SCARI
FFT_LENGTH = 4096

def calc_df(sample_rate: float) -> float:
    # Frequency delta in the linear region
    return sample_rate / FFT_LENGTH


def calc_pqram_info(
    sample_rate: float, pgram_bpo: float
) -> tuple[float, float, float, float, int, float]:

    # Number of linear bins
    N = ceil(pgram_bpo / ln(2))

    df = calc_df(sample_rate)

    # First bin center frequency
    first_center = 2 * df

    # Linear cutoff frequency counting from zero
    # this is the highest linear frequency before going into the log domain
    cutoff = df * (N - 1)

    n_log_bins = ceil(pgram_bpo * log2(FFT_LENGTH / (2 * N)))

    max_freq = sample_rate / 2

    return N, df, first_center, cutoff, n_log_bins, max_freq


def calc_dt(sample_rate: float, pgram_dt: float) -> float:
    df = calc_df(sample_rate)
    quantized_dt = 0.5 / df

    # Calculate the nearest quantized time delta
    return round(pgram_dt / quantized_dt) * quantized_dt

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--fs', default=31250.0, type=float, help='Sample rate in samples per second')
    parser.add_argument('--bpo', default=48.0, type=float, help='Bins per octave in the log-spaced region')
    parser.add_argument('--dt', default=1.0, type=float, help='Desired output rate in seconds')
    a = parser.parse_args()
    sample_rate, pgram_bpo, pgram_dt = a.fs, a.bpo, a.dt

    N, df, first_center, cutoff, n_log_bins, max_freq = calc_pqram_info(sample_rate, pgram_bpo)
    dt_achieved = calc_dt(sample_rate, pgram_dt)

    print('%u linear bands at %.5f Hz spacing from %.5f to %.3f Hz inclusive with %d log bins and a max freqency of %.3f' % (N - 2, df, first_center, cutoff, n_log_bins, max_freq))
    print('every %.5f seconds' % dt_achieved)

main()
