import pytest

from analysis import bridge, drivers, load
from make_data import make_data


@pytest.fixture
def df(tmp_path):
    path = tmp_path / "s.csv"
    make_data().to_csv(path, index=False)
    return load(path)


def test_bridge_adds_up(df):
    for part in (df, df[df.region == "West"], df[df["product"] == "Smartphone A"]):
        b = bridge(part)
        assert b["revenue_before"] + b["volume"] + b["mix"] + b["price"] == pytest.approx(b["revenue_after"])


def test_planted_causes_are_found(df):
    assert drivers(df, "region").index[0] == "West"
    assert drivers(df, "product").index[0].startswith("Laptop")
    b = bridge(df)
    assert b["volume"] < 0 and b["mix"] < 0 and b["price"] < 0
