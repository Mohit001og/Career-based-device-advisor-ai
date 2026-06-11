"""API request and response schemas."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field


class Device(BaseModel):
    name: str
    brand: str
    price: int
    cpu: str
    ram: int
    storage: int
    gpu: str
    battery: int
    category: str
    future_proof_score: int | None = None
    suitability_score: float | None = None


class RecommendationRequest(BaseModel):
    budget: float = Field(..., gt=0, description="Maximum device price in INR.")
    min_ram: int = Field(8, gt=0, description="Minimum RAM in GB.")
    preferred_cpu: str = Field("", description="CPU keyword, such as i5, i7, Ryzen 7, M3.")
    gpu_required: bool = False


class RecommendationResponse(BaseModel):
    count: int
    devices: list[Device]


class ProfileRequest(BaseModel):
    career_role: str = Field(..., min_length=1)
    budget: float = Field(..., gt=0)
    usage_duration: str = Field("2 Years", min_length=1)
    selected_tasks: list[str] = Field(default_factory=list)


class ProfileAnalysis(BaseModel):
    recommended_specs: dict[str, str]
    reasoning: str
    future_proof_score: int
    priority_features: list[str]
    warnings: list[str] = Field(default_factory=list)


class ProfileResponse(BaseModel):
    analysis: ProfileAnalysis
    recommendations: list[Device]


class CompareRequest(BaseModel):
    device_a: str = Field(..., min_length=1)
    device_b: str = Field(..., min_length=1)


class CompareResponse(BaseModel):
    winner: str
    reason: str
    comparison: dict[str, Any]


class FutureProofRequest(BaseModel):
    name: str = Field(..., min_length=1)


class FutureProofResponse(BaseModel):
    name: str
    future_proof_score: int
