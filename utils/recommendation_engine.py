"""Laptop recommendation utilities for Career Based Device Advisor AI.

This module is intentionally UI-free. It loads a curated laptop dataset,
filters devices against user constraints, ranks matches, scores future
readiness, and compares two devices for downstream Streamlit integration.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

import pandas as pd


DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "devices.csv"
REQUIRED_COLUMNS = {
    "name",
    "brand",
    "price",
    "cpu",
    "ram",
    "storage",
    "gpu",
    "battery",
    "category",
}
DISCRETE_GPU_KEYWORDS = ("nvidia", "rtx", "gtx", "radeon rx", "arc a")
__all__ = [
    "get_devices",
    "load_dataset",
    "recommend_devices",
    "future_proof_score",
    "compare_devices",
]


def load_dataset() -> pd.DataFrame:
    """Load and validate the laptop dataset.

    Returns:
        A normalized pandas DataFrame containing laptop records.

    Raises:
        FileNotFoundError: If the dataset file is missing.
        ValueError: If required columns or numeric values are invalid.
    """

    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Device dataset not found at: {DATA_PATH}")

    try:
        devices = pd.read_csv(DATA_PATH)
    except pd.errors.ParserError as exc:
        raise ValueError("Device dataset is not a valid CSV file.") from exc

    missing_columns = REQUIRED_COLUMNS.difference(devices.columns)
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise ValueError(f"Device dataset is missing required columns: {missing}")

    devices = devices.copy()
    for column in ("price", "ram", "storage", "battery"):
        devices[column] = pd.to_numeric(devices[column], errors="coerce")

    if devices[["price", "ram", "storage", "battery"]].isna().any().any():
        raise ValueError("Device dataset contains invalid numeric values.")

    return devices


def get_devices() -> pd.DataFrame:
    """Return all available devices."""

    return load_dataset()


def recommend_devices(
    budget: int | float,
    min_ram: int,
    preferred_cpu: str,
    gpu_required: bool = False,
) -> pd.DataFrame:
    """Recommend the top three laptops matching the user's requirements.

    Args:
        budget: Maximum affordable laptop price.
        min_ram: Minimum RAM required in GB.
        preferred_cpu: CPU family or keyword, such as "i7", "Ryzen 7", or "M3".
        gpu_required: Whether a dedicated GPU is mandatory.

    Returns:
        A DataFrame with up to three ranked recommendations and score columns.

    Raises:
        ValueError: If budget or min_ram are invalid.
    """

    if budget <= 0:
        raise ValueError("Budget must be greater than zero.")
    if min_ram <= 0:
        raise ValueError("Minimum RAM must be greater than zero.")

    devices = load_dataset()
    matches = devices[(devices["price"] <= budget) & (devices["ram"] >= min_ram)].copy()

    cpu_query = preferred_cpu.strip().lower() if preferred_cpu else ""
    if cpu_query:
        matches = matches[matches["cpu"].str.lower().str.contains(cpu_query, regex=False)]

    if gpu_required:
        matches = matches[matches["gpu"].apply(_has_discrete_gpu)]

    if matches.empty:
        return _empty_recommendation_frame(devices)

    matches["future_proof_score"] = matches.apply(future_proof_score, axis=1)
    matches["suitability_score"] = matches.apply(
        lambda device: _suitability_score(device, budget, min_ram, gpu_required),
        axis=1,
    )

    sort_columns = ["suitability_score", "future_proof_score", "price", "battery"]
    return (
        matches.sort_values(sort_columns, ascending=[False, False, True, False])
        .head(3)
        .reset_index(drop=True)
    )


def future_proof_score(device: pd.Series | dict[str, Any]) -> int:
    """Calculate a 0-100 future-readiness score for a laptop."""

    ram = _to_float(device.get("ram", 0))
    storage = _to_float(device.get("storage", 0))
    cpu = str(device.get("cpu", ""))
    gpu = str(device.get("gpu", ""))

    ram_score = min(30, int((ram / 32) * 30))
    storage_score = min(20, int((storage / 1024) * 20))
    cpu_score = _cpu_score(cpu)
    gpu_score = 20 if _has_discrete_gpu(gpu) else 8

    return max(0, min(100, ram_score + storage_score + cpu_score + gpu_score))


def compare_devices(
    device1: pd.Series | dict[str, Any],
    device2: pd.Series | dict[str, Any],
) -> dict[str, Any]:
    """Compare two laptops and return the stronger overall recommendation."""

    first = _as_dict(device1)
    second = _as_dict(device2)

    first_score = future_proof_score(first)
    second_score = future_proof_score(second)

    if _wins_comparison(first, second, first_score, second_score):
        winner = str(first.get("name", "Device 1"))
        reason = _comparison_reason(first, second, first_score, second_score)
    else:
        winner = str(second.get("name", "Device 2"))
        reason = _comparison_reason(second, first, second_score, first_score)

    return {
        "winner": winner,
        "reason": reason,
        "comparison": {
            "cpu": _compare_text(first, second, "cpu"),
            "ram": _compare_number(first, second, "ram", "GB"),
            "storage": _compare_number(first, second, "storage", "GB SSD"),
            "gpu": _compare_text(first, second, "gpu"),
        },
    }


def _empty_recommendation_frame(devices: pd.DataFrame) -> pd.DataFrame:
    columns = list(devices.columns) + ["future_proof_score", "suitability_score"]
    return pd.DataFrame(columns=columns)


def _suitability_score(
    device: pd.Series,
    budget: int | float,
    min_ram: int,
    gpu_required: bool,
) -> float:
    future_score = future_proof_score(device)
    ram_bonus = min(15.0, max(0.0, (float(device["ram"]) - min_ram) * 1.5))
    budget_efficiency = max(0.0, 20.0 * (1.0 - (float(device["price"]) / float(budget))))
    battery_bonus = min(10.0, float(device["battery"]) / 2.0)
    gpu_bonus = 15.0 if gpu_required and _has_discrete_gpu(device["gpu"]) else 0.0

    return round(future_score + ram_bonus + budget_efficiency + battery_bonus + gpu_bonus, 2)


def _cpu_score(cpu: str) -> int:
    cpu_lower = cpu.lower()

    if "ultra 7" in cpu_lower or "ultra 9" in cpu_lower:
        return 30
    if "ultra 5" in cpu_lower:
        return 27
    if "m3" in cpu_lower:
        return 30
    if "m2" in cpu_lower:
        return 22

    intel_generation = _extract_intel_generation(cpu_lower)
    if intel_generation >= 14:
        return 30
    if intel_generation == 13:
        return 25
    if intel_generation == 12:
        return 20

    ryzen_generation = _extract_ryzen_generation(cpu_lower)
    if ryzen_generation >= 7:
        return 27
    if ryzen_generation >= 5:
        return 20

    return 15


def _extract_intel_generation(cpu: str) -> int:
    match = re.search(r"i[3579]-(\d{2})\d+", cpu)
    return int(match.group(1)) if match else 0


def _extract_ryzen_generation(cpu: str) -> int:
    match = re.search(r"ryzen\s+[3579]\s+(\d)", cpu)
    return int(match.group(1)) if match else 0


def _has_discrete_gpu(gpu: Any) -> bool:
    gpu_text = str(gpu).strip().lower()
    if not gpu_text or "integrated" in gpu_text or "iris xe" in gpu_text:
        return False
    return any(keyword in gpu_text for keyword in DISCRETE_GPU_KEYWORDS)


def _wins_comparison(
    first: dict[str, Any],
    second: dict[str, Any],
    first_score: int,
    second_score: int,
) -> bool:
    if first_score != second_score:
        return first_score > second_score
    return _to_float(first.get("price", 0)) <= _to_float(second.get("price", 0))


def _comparison_reason(
    winner: dict[str, Any],
    runner_up: dict[str, Any],
    winner_score: int,
    runner_up_score: int,
) -> str:
    winner_name = str(winner.get("name", "The winning device"))
    runner_up_name = str(runner_up.get("name", "the other device"))

    if winner_score > runner_up_score:
        return (
            f"{winner_name} wins with a stronger future-proof score "
            f"({winner_score} vs {runner_up_score}) than {runner_up_name}."
        )

    return (
        f"{winner_name} wins on overall value because it offers similar long-term "
        f"capability at a better price than {runner_up_name}."
    )


def _compare_text(
    first: dict[str, Any],
    second: dict[str, Any],
    field: str,
) -> str:
    return f"{first.get(field, 'Unknown')} vs {second.get(field, 'Unknown')}"


def _compare_number(
    first: dict[str, Any],
    second: dict[str, Any],
    field: str,
    unit: str,
) -> str:
    first_value = _to_float(first.get(field, 0))
    second_value = _to_float(second.get(field, 0))
    return f"{first_value:g} {unit} vs {second_value:g} {unit}"


def _as_dict(device: pd.Series | dict[str, Any]) -> dict[str, Any]:
    if isinstance(device, pd.Series):
        return device.to_dict()
    if isinstance(device, dict):
        return device
    raise TypeError("Device must be a pandas Series or dictionary.")


def _to_float(value: Any) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0
