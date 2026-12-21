from src import config


def test_two_instruments_and_one_benchmark():
    assert len(config.INSTRUMENTS) == 2
    assert config.BENCHMARK["ticker"] not in [i["ticker"] for i in config.INSTRUMENTS]


def test_tickers_are_unique():
    tickers = config.all_tickers()
    assert len(tickers) == len(set(tickers))


def test_apple_is_excluded():
    assert "AAPL" not in config.all_tickers()


def test_benchmark_comes_first():
    assert config.all_tickers()[0] == config.BENCHMARK["ticker"]


def test_fixture_matches_config(sample_prices):
    assert list(sample_prices.columns) == config.all_tickers()
    assert sample_prices.index.is_monotonic_increasing
