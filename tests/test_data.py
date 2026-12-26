"""Data checks for the cleaned NYC short-term rental listings.

Every expected value is read from ``config.yaml``. The tests validate the
cleaned file written by ``data_workflow.ipynb`` (``clean_listings.csv``)
against the configuration thresholds and against the raw file
(``AB_NYC_2019.csv``).
"""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent

# Raw column order with "host_name" removed, because it is dropped as a
# personal identifier by drop_personal_identifiers in the notebook.
EXPECTED_COLUMNS = [
    "id",
    "name",
    "host_id",
    "neighbourhood_group",
    "neighbourhood",
    "latitude",
    "longitude",
    "room_type",
    "price",
    "minimum_nights",
    "number_of_reviews",
    "last_review",
    "reviews_per_month",
    "calculated_host_listings_count",
    "availability_365",
]

EXPECTED_BOROUGHS = ["Bronx", "Brooklyn", "Manhattan", "Queens", "Staten Island"]


@pytest.fixture(scope="session")
def config():
    """Load the shared configuration from config.yaml."""
    with open(REPO_ROOT / "config.yaml", "r", encoding="utf-8") as config_file:
        return yaml.safe_load(config_file)


@pytest.fixture(scope="session")
def data(config):
    """Load the cleaned listings written by the notebook."""
    return pd.read_csv(REPO_ROOT / config["paths"]["clean_csv"])


@pytest.fixture(scope="session")
def raw_data(config):
    """Load the raw listings file for comparison."""
    return pd.read_csv(REPO_ROOT / config["paths"]["raw_csv"])


@pytest.fixture(scope="session")
def min_price(config):
    """Return the configured minimum nightly price in dollars."""
    return float(config["cleaning"]["min_price"])


@pytest.fixture(scope="session")
def max_price(config):
    """Return the configured maximum nightly price in dollars."""
    return float(config["cleaning"]["max_price"])


@pytest.fixture(scope="session")
def kl_threshold(config):
    """Return the configured KL divergence threshold for the borough distribution."""
    return float(config["tests"]["kl_threshold"])


def kl_divergence(counts_p, counts_q):
    """Return the KL divergence between two count vectors (numpy only, natural log).

    Both vectors are normalised to probability distributions before the
    divergence is computed, so only the relative borough shares matter.
    """
    probabilities_p = counts_p.astype(float) / counts_p.sum()
    probabilities_q = counts_q.astype(float) / counts_q.sum()
    return float(np.sum(probabilities_p * np.log(probabilities_p / probabilities_q)))


def test_column_names(data):
    """The cleaned data must have exactly the expected columns in the expected order."""
    assert list(data.columns) == EXPECTED_COLUMNS


def test_borough_names(data):
    """The data must contain exactly the five New York City boroughs."""
    assert sorted(data["neighbourhood_group"].unique()) == EXPECTED_BOROUGHS


def test_proper_boundaries(data, config):
    """Every listing must fall inside the configured NYC longitude/latitude box."""
    cleaning = config["cleaning"]
    inside = data["longitude"].between(
        cleaning["nyc_longitude_min"], cleaning["nyc_longitude_max"], inclusive="both"
    ) & data["latitude"].between(
        cleaning["nyc_latitude_min"], cleaning["nyc_latitude_max"], inclusive="both"
    )
    assert int(np.sum(~inside)) == 0


def test_price_range(data, min_price, max_price):
    """Every nightly price must fall inside the configured inclusive price window."""
    assert bool(data["price"].between(min_price, max_price).all())


def test_row_count(data, config):
    """The cleaned data must be larger than min_rows and smaller than max_rows."""
    min_rows = config["tests"]["min_rows"]
    max_rows = config["tests"]["max_rows"]
    assert min_rows < data.shape[0] < max_rows


def test_review_fields_consistent(data):
    """Missing review fields must occur exactly where number_of_reviews is 0."""
    no_reviews = data["number_of_reviews"] == 0
    last_review_missing = data["last_review"].isna()
    reviews_per_month_missing = data["reviews_per_month"].isna()

    # reviews_per_month is filled with 0 for listings without reviews.
    assert int(reviews_per_month_missing.sum()) == 0
    # last_review stays empty exactly for listings without reviews.
    assert bool((last_review_missing == no_reviews).all())
    # The remaining review dates must parse as valid dates.
    parsed_dates = pd.to_datetime(data["last_review"])
    assert bool(parsed_dates[~last_review_missing].notna().all())


def test_similar_borough_distribution(data, raw_data, kl_threshold):
    """The borough distribution of the cleaned data must stay close to the raw one."""
    clean_counts = data["neighbourhood_group"].value_counts().sort_index()
    raw_counts = raw_data["neighbourhood_group"].value_counts().sort_index()
    assert list(clean_counts.index) == list(raw_counts.index)

    divergence = kl_divergence(clean_counts.to_numpy(), raw_counts.to_numpy())
    assert divergence < kl_threshold
