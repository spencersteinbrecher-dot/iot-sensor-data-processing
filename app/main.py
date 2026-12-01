from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Query

from app import database
from app.models import (
    SensorReading,
    SensorResponse,
    SensorStatistics,
)
from app.processor import detect_anomaly


@asynccontextmanager
async def lifespan(app: FastAPI):
    database.initialize_database()
    yield


app = FastAPI(
    title="IoT Sensor Data Processing API",
    description="Sensor ingestion, monitoring, and anomaly detection",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post(
    "/api/v1/readings",
    response_model=SensorResponse,
    status_code=201,
)
def create_reading(reading: SensorReading):
    is_anomaly, reason = detect_anomaly(reading)

    return database.insert_reading(
        reading,
        is_anomaly,
        reason,
    )


@app.get(
    "/api/v1/readings",
    response_model=list[SensorResponse],
)
def list_readings(
    sensor_id: str | None = None,
    limit: int = Query(default=100, ge=1, le=1000),
):
    return database.get_readings(sensor_id, limit)


@app.get(
    "/api/v1/anomalies",
    response_model=list[SensorResponse],
)
def list_anomalies(
    limit: int = Query(default=100, ge=1, le=1000),
):
    return database.get_readings(
        limit=limit,
        anomalies_only=True,
    )


@app.get(
    "/api/v1/sensors/{sensor_id}/statistics",
    response_model=SensorStatistics,
)
def sensor_statistics(sensor_id: str):
    statistics = database.get_statistics(sensor_id)

    if statistics is None:
        raise HTTPException(
            status_code=404,
            detail="Sensor readings not found",
        )

    return statistics
