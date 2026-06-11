"""Backend service layer built on top of the local recommendation engine."""

from __future__ import annotations

from typing import Any

import pandas as pd

from utils.recommendation_engine import (
    compare_devices,
    future_proof_score,
    get_devices,
    recommend_devices,
)


TASK_RULES = {
    "ai/ml": {"min_ram": 16, "preferred_cpu": "Ryzen 7", "gpu_required": True},
    "gaming": {"min_ram": 16, "preferred_cpu": "Ryzen 7", "gpu_required": True},
    "video editing": {"min_ram": 16, "preferred_cpu": "i7", "gpu_required": True},
    "android development": {"min_ram": 16, "preferred_cpu": "i7", "gpu_required": False},
    "coding": {"min_ram": 16, "preferred_cpu": "i5", "gpu_required": False},
    "office work": {"min_ram": 8, "preferred_cpu": "i5", "gpu_required": False},
}


ROLE_RULES = {
    "ai engineer": {"min_ram": 16, "preferred_cpu": "Ryzen 7", "gpu_required": True},
    "data scientist": {"min_ram": 16, "preferred_cpu": "Ryzen 7", "gpu_required": True},
    "cybersecurity": {"min_ram": 16, "preferred_cpu": "i7", "gpu_required": False},
    "video editor": {"min_ram": 16, "preferred_cpu": "i7", "gpu_required": True},
    "software developer": {"min_ram": 16, "preferred_cpu": "i5", "gpu_required": False},
    "college student": {"min_ram": 8, "preferred_cpu": "i5", "gpu_required": False},
}


def devices_as_records(devices: pd.DataFrame) -> list[dict[str, Any]]:
    records = devices.to_dict(orient="records")
    for record in records:
        for key in ("price", "ram", "storage", "battery", "future_proof_score"):
            if key in record and pd.notna(record[key]):
                record[key] = int(record[key])
        if "suitability_score" in record and pd.notna(record["suitability_score"]):
            record["suitability_score"] = float(record["suitability_score"])
    return records


def list_devices() -> list[dict[str, Any]]:
    devices = get_devices().copy()
    devices["future_proof_score"] = devices.apply(future_proof_score, axis=1)
    return devices_as_records(devices)


def get_device_by_name(name: str) -> dict[str, Any]:
    devices = get_devices()
    match = devices[devices["name"].str.casefold() == name.casefold()]
    if match.empty:
        raise ValueError(f"Device not found: {name}")
    return match.iloc[0].to_dict()


def build_recommendations(
    budget: float,
    min_ram: int,
    preferred_cpu: str = "",
    gpu_required: bool = False,
) -> list[dict[str, Any]]:
    recommendations = recommend_devices(
        budget=budget,
        min_ram=min_ram,
        preferred_cpu=preferred_cpu,
        gpu_required=gpu_required,
    )
    return devices_as_records(recommendations)


def compare_by_name(device_a: str, device_b: str) -> dict[str, Any]:
    first = get_device_by_name(device_a)
    second = get_device_by_name(device_b)
    return compare_devices(first, second)


def score_by_name(name: str) -> int:
    device = get_device_by_name(name)
    return future_proof_score(device)


def analyze_profile(
    career_role: str,
    budget: float,
    usage_duration: str,
    selected_tasks: list[str],
) -> dict[str, Any]:
    min_ram, preferred_cpu, gpu_required = infer_recommendation_inputs(
        career_role=career_role,
        selected_tasks=selected_tasks,
    )
    recommendations = build_recommendations(
        budget=budget,
        min_ram=min_ram,
        preferred_cpu=preferred_cpu,
        gpu_required=gpu_required,
    )

    specs = {
        "Processor (CPU)": _cpu_label(preferred_cpu),
        "Memory (RAM)": f"{min_ram} GB or higher",
        "Storage": "512 GB NVMe SSD minimum",
        "Graphics (GPU)": "Dedicated GPU recommended" if gpu_required else "Integrated GPU is acceptable",
        "Display": "Full HD IPS/OLED display",
        "Battery": "6+ hours practical battery life",
        "Operating System": "Windows 11, macOS, or Linux based on your workflow",
    }
    tasks_text = ", ".join(selected_tasks) if selected_tasks else "general productivity"
    analysis = {
        "recommended_specs": specs,
        "reasoning": (
            f"For {career_role}, the selected workload ({tasks_text}) needs at least "
            f"{min_ram} GB RAM with {_cpu_label(preferred_cpu).lower()}. "
            f"This keeps the device useful for {usage_duration} within a budget of INR {int(budget):,}."
        ),
        "future_proof_score": _estimate_profile_score(min_ram, gpu_required, budget),
        "priority_features": _priority_features(selected_tasks, gpu_required),
        "warnings": [] if recommendations else ["No exact match found. Try increasing budget or relaxing CPU/GPU filters."],
    }
    return {"analysis": analysis, "recommendations": recommendations}


def infer_recommendation_inputs(career_role: str, selected_tasks: list[str]) -> tuple[int, str, bool]:
    result = {"min_ram": 8, "preferred_cpu": "", "gpu_required": False}
    role_text = career_role.casefold()

    for role_key, rule in ROLE_RULES.items():
        if role_key in role_text:
            result.update(rule)
            break

    for task in selected_tasks:
        task_text = task.casefold()
        for task_key, rule in TASK_RULES.items():
            if task_key in task_text:
                result["min_ram"] = max(result["min_ram"], rule["min_ram"])
                result["gpu_required"] = result["gpu_required"] or rule["gpu_required"]
                if not result["preferred_cpu"] or rule["gpu_required"]:
                    result["preferred_cpu"] = rule["preferred_cpu"]

    return int(result["min_ram"]), str(result["preferred_cpu"]), bool(result["gpu_required"])


def _cpu_label(preferred_cpu: str) -> str:
    if preferred_cpu:
        return f"Intel Core/AMD equivalent matching '{preferred_cpu}' or better"
    return "Modern Intel Core, AMD Ryzen, or Apple Silicon CPU"


def _priority_features(selected_tasks: list[str], gpu_required: bool) -> list[str]:
    priorities = ["RAM", "CPU"]
    if gpu_required:
        priorities.append("GPU")
    priorities.extend(["Storage", "Battery"])
    return priorities[:4] if selected_tasks else ["CPU", "RAM", "Battery", "Storage"]


def _estimate_profile_score(min_ram: int, gpu_required: bool, budget: float) -> int:
    score = 55
    if min_ram >= 16:
        score += 15
    if gpu_required:
        score += 10
    if budget >= 100000:
        score += 10
    elif budget >= 70000:
        score += 5
    return min(95, score)
