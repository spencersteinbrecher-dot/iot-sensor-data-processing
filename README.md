# IoT Sensor Data Processing System

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)
![Tests](https://img.shields.io/badge/Tests-10%20Passed-brightgreen)

## Overview

A lightweight backend system for collecting, processing,
and monitoring environmental sensor measurements from
IoT devices.

The system provides REST APIs for sensor data ingestion,
threshold-based anomaly detection, historical measurement
retrieval, and statistical analysis.

## Features

- Temperature, humidity, and pressure data ingestion
- Sensor measurement validation
- Threshold-based anomaly detection
- Persistent SQLite database storage
- Sensor-specific measurement filtering
- Environmental measurement statistics
- Automatic OpenAPI and Swagger documentation
- Automated API integration testing

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.11 |
| API Framework | FastAPI |
| Data Validation | Pydantic |
| Database | SQLite |
| HTTP Server | Uvicorn |
| Testing | Pytest and HTTPX |

## Architecture

```mermaid
flowchart TD
    A[IoT Sensor Devices] --> B[FastAPI REST API]
    B --> C[Pydantic Validation]
    C --> D[Sensor Processing]
    D --> E[Anomaly Detection]
    E --> F[(SQLite Database)]
    F --> G[Measurement Statistics]
    F --> H[Historical Data Retrieval]
```

## Project Structure

```text
iot-sensor-data-processing/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── processor.py
├── tests/
│   └── test_api.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

Create a Python virtual environment:

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate on Linux or macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Application

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Interactive API documentation:

http://127.0.0.1:8000/docs

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Application health |
| POST | /api/v1/readings | Submit sensor measurement |
| GET | /api/v1/readings | Retrieve measurements |
| GET | /api/v1/anomalies | Retrieve anomalous measurements |
| GET | /api/v1/sensors/{sensor_id}/statistics | Sensor statistics |

## Example Sensor Reading

```json
{
    "sensor_id": "SENSOR-001",
    "temperature": 25.5,
    "humidity": 55.0,
    "pressure": 1013.25
}
```

## Anomaly Detection

The system uses configurable-in-source engineering
thresholds to identify abnormal environmental measurements.

| Measurement | Normal Range |
|---|---|
| Temperature | 0 to 50 degrees Celsius |
| Relative Humidity | 20 to 80 percent |
| Atmospheric Pressure | 950 to 1050 hPa |

Measurements outside these illustrative ranges are flagged
as anomalies and stored with an explanatory reason.

## Database Configuration

The default SQLite database is sensor_data.db.

A custom database location can be configured using the
SENSOR_DB_PATH environment variable.

## Automated Testing

Run the automated test suite:

```bash
python -m pytest -v
```

Initial test results:

- Total tests: 10
- Passed: 10
- Failed: 0

Tests use isolated temporary SQLite databases.

## Future Improvements

- MQTT communication
- Real-time monitoring dashboard
- Device authentication
- Configurable sensor-specific thresholds
- Time-series database integration
- Statistical and machine learning anomaly detection

## Project Scope

This project is a functional software engineering
demonstration using a 2023-era technology baseline.

It is intended for local development and evaluation,
not production deployment.
