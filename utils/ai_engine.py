"""
AI Engine — Mock Implementation
--------------------------------
This file is a MOCK placeholder for the real Gemini-powered AI engine.
The actual implementation will be provided by the AI team.

Exports:
    analyze_requirements(career_role, budget, usage_duration, tasks) -> dict
"""

from __future__ import annotations
import time


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def analyze_requirements(
    career_role: str,
    budget: float,
    usage_duration: str,
    tasks: list[str],
) -> dict:
    """
    Analyse user requirements and return recommended hardware specifications.

    Parameters
    ----------
    career_role     : e.g. "Data Scientist", "Video Editor"
    budget          : budget in USD
    usage_duration  : e.g. "1–2 years", "3–5 years"
    tasks           : list of task strings, e.g. ["Machine Learning", "3D Rendering"]

    Returns
    -------
    dict with keys:
        recommended_specs   – dict of spec categories → recommended value
        reasoning           – str explanation
        future_proof_score  – int 0–100
        priority_features   – list[str]
        warnings            – list[str]
    """

    # ---- Mock delay to simulate API call ----
    time.sleep(0.6)

    specs, reasoning, future_score, priorities, warnings = _mock_analyze(
        career_role, budget, usage_duration, tasks
    )

    return {
        "recommended_specs": specs,
        "reasoning": reasoning,
        "future_proof_score": future_score,
        "priority_features": priorities,
        "warnings": warnings,
    }


# ---------------------------------------------------------------------------
# Internal mock logic — replace entirely when wiring to Gemini
# ---------------------------------------------------------------------------

_ROLE_PROFILES: dict[str, dict] = {
    "Data Scientist": {
        "cpu": "AMD Ryzen 9 7945HX / Intel Core i9-13980HX",
        "ram": "32 GB DDR5",
        "storage": "1 TB NVMe SSD",
        "gpu": "NVIDIA RTX 4060 (8 GB VRAM)",
        "display": "15.6\" IPS, 2560×1440, 144 Hz",
        "battery": "72 Wh (≈ 6–8 hrs)",
        "weight": "2.0 – 2.4 kg",
        "os": "Windows 11 Pro / Linux dual-boot ready",
        "future_score": 82,
        "priorities": ["High RAM", "CUDA-capable GPU", "Fast NVMe", "Thermals"],
    },
    "Software Developer": {
        "cpu": "Intel Core i7-13700H / AMD Ryzen 7 7745HX",
        "ram": "16 GB DDR5 (32 GB recommended)",
        "storage": "512 GB NVMe SSD",
        "gpu": "NVIDIA RTX 3050 / Integrated Iris Xe",
        "display": "14\" IPS, 1920×1200, 90 Hz",
        "battery": "65 Wh (≈ 8–10 hrs)",
        "weight": "1.4 – 1.8 kg",
        "os": "Windows 11 / macOS / Linux",
        "future_score": 78,
        "priorities": ["Portability", "Keyboard quality", "RAM upgradeability", "Build quality"],
    },
    "Video Editor": {
        "cpu": "Intel Core i9-13980HX / Apple M3 Pro",
        "ram": "32 GB DDR5 (64 GB for 4K+)",
        "storage": "2 TB NVMe SSD",
        "gpu": "NVIDIA RTX 4070 (8 GB VRAM) / Apple M3 Pro GPU",
        "display": "16\" OLED, 3840×2400, 120 Hz, DCI-P3 100%",
        "battery": "99 Wh (≈ 5–7 hrs under load)",
        "weight": "2.1 – 2.5 kg",
        "os": "Windows 11 Pro / macOS",
        "future_score": 88,
        "priorities": ["Color-accurate display", "High VRAM", "Large fast storage", "Cooling"],
    },
    "Graphic Designer": {
        "cpu": "Intel Core i7-1360P / Apple M2",
        "ram": "16 GB DDR5",
        "storage": "512 GB NVMe SSD",
        "gpu": "NVIDIA RTX 3060 / Apple M2 GPU",
        "display": "14\" IPS, 2560×1600, AdobeRGB 95%+",
        "battery": "70 Wh (≈ 8 hrs)",
        "weight": "1.5 – 1.9 kg",
        "os": "Windows 11 / macOS",
        "future_score": 75,
        "priorities": ["Display color accuracy", "Pen/stylus support", "Thin & light", "RAM"],
    },
    "Student": {
        "cpu": "Intel Core i5-1335U / AMD Ryzen 5 7530U",
        "ram": "8 GB DDR4 (16 GB preferred)",
        "storage": "256 GB SSD",
        "gpu": "Intel Iris Xe / AMD Radeon 680M (integrated)",
        "display": "13.3\" IPS, 1920×1080, 60 Hz",
        "battery": "50 Wh (≈ 8–12 hrs)",
        "weight": "1.2 – 1.6 kg",
        "os": "Windows 11 Home / ChromeOS",
        "future_score": 60,
        "priorities": ["Battery life", "Portability", "Price", "Build durability"],
    },
    "Cybersecurity Analyst": {
        "cpu": "AMD Ryzen 7 7745HX / Intel Core i7-13700H",
        "ram": "32 GB DDR5",
        "storage": "1 TB NVMe SSD",
        "gpu": "NVIDIA RTX 3060 / Integrated",
        "display": "15.6\" IPS, 1920×1080, 144 Hz",
        "battery": "72 Wh (≈ 6–8 hrs)",
        "weight": "1.8 – 2.2 kg",
        "os": "Linux (Kali/Ubuntu) / Windows 11",
        "future_score": 80,
        "priorities": ["RAM for VMs", "Ethernet port", "Linux compatibility", "Security chip (TPM 2.0)"],
    },
    "Game Developer": {
        "cpu": "Intel Core i9-13980HX",
        "ram": "32 GB DDR5",
        "storage": "2 TB NVMe SSD",
        "gpu": "NVIDIA RTX 4080 (12 GB VRAM)",
        "display": "17.3\" IPS, 2560×1440, 165 Hz",
        "battery": "90 Wh (≈ 3–5 hrs under load)",
        "weight": "2.5 – 3.0 kg",
        "os": "Windows 11",
        "future_score": 90,
        "priorities": ["GPU performance", "High-refresh display", "Thermals", "Storage speed"],
    },
    "Business / Finance Analyst": {
        "cpu": "Intel Core i7-1355U",
        "ram": "16 GB DDR5",
        "storage": "512 GB NVMe SSD",
        "gpu": "Intel Iris Xe (integrated)",
        "display": "14\" IPS, 1920×1200, 60 Hz, anti-glare",
        "battery": "65 Wh (≈ 10–12 hrs)",
        "weight": "1.2 – 1.5 kg",
        "os": "Windows 11 Pro",
        "future_score": 70,
        "priorities": ["Battery life", "Portability", "Keyboard", "Security (fingerprint/IR camera)"],
    },
}

_DEFAULT_PROFILE = {
    "cpu": "Intel Core i7-1355U",
    "ram": "16 GB DDR5",
    "storage": "512 GB NVMe SSD",
    "gpu": "NVIDIA RTX 3050 / Integrated",
    "display": "15.6\" FHD IPS, 60 Hz",
    "battery": "65 Wh",
    "weight": "1.8 kg",
    "os": "Windows 11",
    "future_score": 70,
    "priorities": ["Performance", "Value for money"],
}


def _mock_analyze(career_role, budget, usage_duration, tasks):
    profile = _ROLE_PROFILES.get(career_role, _DEFAULT_PROFILE)

    specs = {
        "Processor (CPU)": profile["cpu"],
        "Memory (RAM)": profile["ram"],
        "Storage": profile["storage"],
        "Graphics (GPU)": profile["gpu"],
        "Display": profile["display"],
        "Battery": profile["battery"],
        "Weight": profile["weight"],
        "Operating System": profile["os"],
    }

    # Adjust recommendations based on budget
    if budget < 800:
        specs["Memory (RAM)"] = "8 GB DDR4"
        specs["Storage"] = "256 GB SSD"
        specs["Graphics (GPU)"] = "Integrated Graphics"
        budget_note = "⚠️ Budget is tight — some compromises on specs are expected."
    elif budget < 1500:
        budget_note = "✅ Good mid-range budget — solid performance devices available."
    else:
        budget_note = "🚀 Premium budget — top-tier devices well within reach."

    # Reasoning text
    task_str = ", ".join(tasks) if tasks else "general use"
    reasoning = (
        f"As a **{career_role}**, your primary workloads include **{task_str}**. "
        f"Over a **{usage_duration}** usage horizon, we recommend prioritising "
        f"{', '.join(profile['priorities'][:3])}. "
        f"{budget_note} "
        f"The selected specifications are optimised for productivity, reliability, "
        f"and longevity within your stated budget of **${budget:,.0f}**."
    )

    # Future-proof score adjusted by duration
    score = profile["future_score"]
    if "5" in usage_duration or "4" in usage_duration:
        score = min(100, score + 5)
    elif "1" in usage_duration:
        score = max(0, score - 8)

    warnings = []
    if budget < 800:
        warnings.append("Budget below $800 may limit upgrade options and longevity.")
    if "Machine Learning" in tasks or "AI/Deep Learning" in tasks:
        warnings.append("ML workloads benefit greatly from a dedicated NVIDIA GPU with CUDA support.")
    if "4K Video Editing" in tasks and budget < 2000:
        warnings.append("4K editing is resource-intensive; consider budgeting above $2,000 for smooth performance.")

    return specs, reasoning, score, profile["priorities"], warnings
