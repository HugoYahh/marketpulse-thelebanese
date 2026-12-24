"""Performance of each series over the whole period."""


def total_return_pct(series):
    """Return between the first and the last price, in percent."""
    if len(series) < 2:
        raise ValueError("At least two prices are needed to compute a return.")
    return (series.iloc[-1] / series.iloc[0] - 1) * 100


def excess_return_pts(instrument_return_pct, benchmark_return_pct):
    """Gap between an instrument and the benchmark, in percentage points."""
    return instrument_return_pct - benchmark_return_pct
