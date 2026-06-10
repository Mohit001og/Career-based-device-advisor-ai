"""
Recommendation Engine — Mock Implementation
-------------------------------------------
This file is a MOCK placeholder for the real recommendation engine.
The actual implementation will be provided by the recommendation team.

Exports:
    recommend_devices(specs, budget, career_role) -> list[dict]
"""

from __future__ import annotations
import random


# ---------------------------------------------------------------------------
# Device catalogue (mock data)
# ---------------------------------------------------------------------------

_DEVICE_CATALOGUE = [
    # ── Data Science / AI ──────────────────────────────────────────────────
    {
        "name": "ASUS ROG Zephyrus G16 (2024)",
        "brand": "ASUS",
        "category": "Performance",
        "price": 1899,
        "cpu": "AMD Ryzen 9 7945HX",
        "ram": "32 GB DDR5",
        "storage": "1 TB NVMe SSD",
        "gpu": "NVIDIA RTX 4070 (8 GB)",
        "display": "16\" QHD+ OLED, 240 Hz",
        "battery_life": "8 hrs",
        "weight": "1.95 kg",
        "os": "Windows 11",
        "score": 91,
        "pros": ["Exceptional CPU performance", "Stunning OLED display", "Slim & light for a powerhouse"],
        "cons": ["Premium price", "Fan noise under load"],
        "best_for": ["Data Scientist", "Game Developer", "Video Editor"],
        "image_url": "https://via.placeholder.com/300x200?text=ASUS+ROG+G16",
    },
    {
        "name": "Lenovo ThinkPad X1 Carbon Gen 11",
        "brand": "Lenovo",
        "category": "Business",
        "price": 1649,
        "cpu": "Intel Core i7-1365U",
        "ram": "32 GB LPDDR5",
        "storage": "1 TB SSD",
        "gpu": "Intel Iris Xe",
        "display": "14\" IPS, 2880×1800, 60 Hz",
        "battery_life": "15 hrs",
        "weight": "1.12 kg",
        "os": "Windows 11 Pro",
        "score": 88,
        "pros": ["Featherlight (1.12 kg)", "Outstanding keyboard", "Exceptional battery"],
        "cons": ["No dedicated GPU", "Expensive for specs"],
        "best_for": ["Software Developer", "Business / Finance Analyst", "Cybersecurity Analyst"],
        "image_url": "https://via.placeholder.com/300x200?text=ThinkPad+X1+Carbon",
    },
    {
        "name": "Apple MacBook Pro 16\" M3 Pro",
        "brand": "Apple",
        "category": "Creative Pro",
        "price": 2499,
        "cpu": "Apple M3 Pro (12-core)",
        "ram": "36 GB Unified",
        "storage": "512 GB SSD",
        "gpu": "Apple M3 Pro GPU (18-core)",
        "display": "16.2\" Liquid Retina XDR, 120 Hz",
        "battery_life": "22 hrs",
        "weight": "2.14 kg",
        "os": "macOS Sonoma",
        "score": 95,
        "pros": ["Best-in-class performance per watt", "Incredible battery life", "Premium build"],
        "cons": ["Very expensive", "Limited port selection (base)", "macOS ecosystem lock-in"],
        "best_for": ["Video Editor", "Graphic Designer", "Software Developer"],
        "image_url": "https://via.placeholder.com/300x200?text=MacBook+Pro+M3",
    },
    {
        "name": "Dell XPS 15 (9530)",
        "brand": "Dell",
        "category": "Performance",
        "price": 1899,
        "cpu": "Intel Core i9-13900H",
        "ram": "32 GB DDR5",
        "storage": "1 TB NVMe SSD",
        "gpu": "NVIDIA RTX 4060 (8 GB)",
        "display": "15.6\" OLED, 3456×2160, 60 Hz",
        "battery_life": "7 hrs",
        "weight": "1.86 kg",
        "os": "Windows 11 Home",
        "score": 89,
        "pros": ["Gorgeous OLED display", "Premium build quality", "Strong GPU"],
        "cons": ["Average battery", "Gets warm under load", "Pricey"],
        "best_for": ["Video Editor", "Graphic Designer", "Data Scientist"],
        "image_url": "https://via.placeholder.com/300x200?text=Dell+XPS+15",
    },
    {
        "name": "HP Spectre x360 14",
        "brand": "HP",
        "category": "2-in-1",
        "price": 1499,
        "cpu": "Intel Core i7-1355U",
        "ram": "16 GB LPDDR5",
        "storage": "512 GB NVMe SSD",
        "gpu": "Intel Iris Xe",
        "display": "13.5\" OLED, 2800×1800, 60 Hz",
        "battery_life": "12 hrs",
        "weight": "1.36 kg",
        "os": "Windows 11 Home",
        "score": 83,
        "pros": ["Versatile 2-in-1 design", "Beautiful OLED", "Solid battery"],
        "cons": ["No dedicated GPU", "Limited upgrade options"],
        "best_for": ["Graphic Designer", "Student", "Business / Finance Analyst"],
        "image_url": "https://via.placeholder.com/300x200?text=HP+Spectre+x360",
    },
    {
        "name": "MSI Titan GT77 HX",
        "brand": "MSI",
        "category": "Gaming",
        "price": 3299,
        "cpu": "Intel Core i9-13980HX",
        "ram": "64 GB DDR5",
        "storage": "2 TB NVMe SSD",
        "gpu": "NVIDIA RTX 4090 (16 GB)",
        "display": "17.3\" IPS, 4K UHD, 144 Hz",
        "battery_life": "3 hrs",
        "weight": "3.3 kg",
        "os": "Windows 11 Home",
        "score": 97,
        "pros": ["Absolute raw power", "RTX 4090 desktop-class GPU", "64 GB RAM"],
        "cons": ["Very heavy", "Poor battery", "Loud & hot"],
        "best_for": ["Game Developer", "Video Editor", "Data Scientist"],
        "image_url": "https://via.placeholder.com/300x200?text=MSI+Titan+GT77",
    },
    {
        "name": "Acer Swift 3 (2024)",
        "brand": "Acer",
        "category": "Budget",
        "price": 649,
        "cpu": "AMD Ryzen 5 7530U",
        "ram": "8 GB DDR4",
        "storage": "256 GB NVMe SSD",
        "gpu": "AMD Radeon 680M (integrated)",
        "display": "14\" IPS, 1920×1080, 60 Hz",
        "battery_life": "10 hrs",
        "weight": "1.45 kg",
        "os": "Windows 11 Home",
        "score": 70,
        "pros": ["Affordable", "Good battery", "Light & portable"],
        "cons": ["Limited RAM", "Small storage", "No dedicated GPU"],
        "best_for": ["Student", "Business / Finance Analyst"],
        "image_url": "https://via.placeholder.com/300x200?text=Acer+Swift+3",
    },
    {
        "name": "Lenovo Legion Pro 5i Gen 8",
        "brand": "Lenovo",
        "category": "Gaming",
        "price": 1599,
        "cpu": "Intel Core i7-13700HX",
        "ram": "16 GB DDR5 (up to 32 GB)",
        "storage": "512 GB SSD",
        "gpu": "NVIDIA RTX 4070 (8 GB)",
        "display": "16\" IPS, 2560×1600, 165 Hz",
        "battery_life": "6 hrs",
        "weight": "2.4 kg",
        "os": "Windows 11 Home",
        "score": 86,
        "pros": ["Great GPU for price", "High-refresh display", "Upgradeable RAM"],
        "cons": ["Average battery", "Bulky design"],
        "best_for": ["Game Developer", "Data Scientist", "Video Editor"],
        "image_url": "https://via.placeholder.com/300x200?text=Legion+Pro+5i",
    },
    {
        "name": "Framework Laptop 16",
        "brand": "Framework",
        "category": "Modular",
        "price": 1449,
        "cpu": "AMD Ryzen 7 7745HX",
        "ram": "32 GB DDR5",
        "storage": "1 TB NVMe SSD",
        "gpu": "AMD Radeon RX 7700S (8 GB)",
        "display": "16\" IPS, 2560×1600, 165 Hz",
        "battery_life": "7 hrs",
        "weight": "2.1 kg",
        "os": "Windows 11 / Linux",
        "score": 80,
        "pros": ["Fully modular & repairable", "Linux-friendly", "Expandable ports"],
        "cons": ["Limited brand support ecosystem", "Heavier than competitors"],
        "best_for": ["Software Developer", "Cybersecurity Analyst"],
        "image_url": "https://via.placeholder.com/300x200?text=Framework+16",
    },
    {
        "name": "ASUS ProArt Studiobook 16 OLED",
        "brand": "ASUS",
        "category": "Creative Pro",
        "price": 2299,
        "cpu": "Intel Core i9-13980HX",
        "ram": "64 GB DDR5",
        "storage": "2 TB NVMe SSD",
        "gpu": "NVIDIA RTX 4070 (8 GB)",
        "display": "16\" OLED, 3840×2400, 120 Hz, DCI-P3 99%",
        "battery_life": "6 hrs",
        "weight": "2.4 kg",
        "os": "Windows 11 Pro",
        "score": 93,
        "pros": ["Professional OLED display", "Massive RAM", "Dial control wheel"],
        "cons": ["Expensive", "Short battery under load"],
        "best_for": ["Video Editor", "Graphic Designer", "Data Scientist"],
        "image_url": "https://via.placeholder.com/300x200?text=ASUS+ProArt+16",
    },
]


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def recommend_devices(
    specs: dict,
    budget: float,
    career_role: str,
    top_n: int = 4,
) -> list[dict]:
    """
    Return a ranked list of recommended devices.

    Parameters
    ----------
    specs       : dict from analyze_requirements()["recommended_specs"]
    budget      : user's budget in USD
    career_role : e.g. "Data Scientist"
    top_n       : number of devices to return

    Returns
    -------
    list of device dicts, sorted by match_score descending
    """

    results = []
    for device in _DEVICE_CATALOGUE:
        # Budget filter (allow ±20% over budget as stretch)
        if device["price"] > budget * 1.2:
            continue

        # Score = base device score + role-match bonus
        match_score = device["score"]
        if career_role in device.get("best_for", []):
            match_score += 8

        # Budget comfort bonus — closer to budget ceiling = slightly better match
        budget_ratio = device["price"] / budget
        if 0.7 <= budget_ratio <= 1.0:
            match_score += 5
        elif budget_ratio < 0.5:
            match_score -= 5  # Under-powered for budget

        match_score = min(100, match_score)

        results.append({**device, "match_score": match_score})

    # Sort by match_score, then price descending as tiebreaker
    results.sort(key=lambda d: (-d["match_score"], -d["price"]))

    # Fallback: if nothing fits budget, return cheapest options
    if not results:
        fallback = sorted(_DEVICE_CATALOGUE, key=lambda d: d["price"])
        results = [{**d, "match_score": max(0, d["score"] - 15)} for d in fallback]

    return results[:top_n]
