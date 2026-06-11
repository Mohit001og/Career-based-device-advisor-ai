"""FastAPI application entry point."""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from backend.schemas import (
    CompareRequest,
    CompareResponse,
    FutureProofRequest,
    FutureProofResponse,
    ProfileRequest,
    ProfileResponse,
    RecommendationRequest,
    RecommendationResponse,
)
from backend.services import (
    analyze_profile,
    build_recommendations,
    compare_by_name,
    list_devices,
    score_by_name,
)


app = FastAPI(
    title="Career Based Device Advisor AI API",
    version="1.0.0",
    description="Backend API for laptop recommendations, profile analysis, and device comparison.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Career Based Device Advisor AI API is running."}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/devices")
def devices() -> dict[str, object]:
    records = list_devices()
    return {"count": len(records), "devices": records}


@app.post("/recommendations", response_model=RecommendationResponse)
def recommendations(payload: RecommendationRequest) -> RecommendationResponse:
    try:
        records = build_recommendations(
            budget=payload.budget,
            min_ram=payload.min_ram,
            preferred_cpu=payload.preferred_cpu,
            gpu_required=payload.gpu_required,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return RecommendationResponse(count=len(records), devices=records)


@app.post("/profile", response_model=ProfileResponse)
def profile(payload: ProfileRequest) -> ProfileResponse:
    try:
        result = analyze_profile(
            career_role=payload.career_role,
            budget=payload.budget,
            usage_duration=payload.usage_duration,
            selected_tasks=payload.selected_tasks,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return ProfileResponse(**result)


@app.post("/compare", response_model=CompareResponse)
def compare(payload: CompareRequest) -> CompareResponse:
    if payload.device_a.casefold() == payload.device_b.casefold():
        raise HTTPException(status_code=400, detail="Choose two different devices.")
    try:
        result = compare_by_name(payload.device_a, payload.device_b)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return CompareResponse(**result)


@app.post("/future-proof-score", response_model=FutureProofResponse)
def future_score(payload: FutureProofRequest) -> FutureProofResponse:
    try:
        score = score_by_name(payload.name)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return FutureProofResponse(name=payload.name, future_proof_score=score)
