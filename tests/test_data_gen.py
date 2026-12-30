
from src.matcher.data_gen import generate_dataset


def test_reproducibility():
    run1 = generate_dataset(seed=42)
    run2 = generate_dataset(seed=42)

    assert run1 == run2


def test_dataset_counts():
    dataset = generate_dataset(seed=42)

    assert len(dataset["candidates"]) == 300
    assert len(dataset["jobs"]) == 60
    assert len(dataset["outcomes"]) == 1200


def test_different_seeds():
    run1 = generate_dataset(seed=42)
    run2 = generate_dataset(seed=100)

    assert run1 != run2
