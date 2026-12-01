from app.models import SensorReading


def detect_anomaly(reading: SensorReading) -> tuple[bool, str]:
    reasons = []

    if not 0 <= reading.temperature <= 50:
        reasons.append("Temperature outside normal range")

    if not 20 <= reading.humidity <= 80:
        reasons.append("Humidity outside normal range")

    if not 950 <= reading.pressure <= 1050:
        reasons.append("Pressure outside normal range")

    return bool(reasons), "; ".join(reasons)
