from datetime import datetime, timezone

from pydantic import BaseModel, Field


class SensorReading(BaseModel):
    sensor_id: str = Field(min_length=1, max_length=50)
    temperature: float = Field(ge=-80, le=150)
    humidity: float = Field(ge=0, le=100)
    pressure: float = Field(ge=300, le=1200)
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class SensorResponse(SensorReading):
    id: int
    is_anomaly: bool
    anomaly_reason: str


class SensorStatistics(BaseModel):
    sensor_id: str
    total_readings: int
    average_temperature: float
    average_humidity: float
    average_pressure: float
    anomaly_count: int
