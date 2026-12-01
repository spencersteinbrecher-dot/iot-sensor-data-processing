import os
import sqlite3

from contextlib import contextmanager

from app.models import SensorReading


DB_PATH = os.getenv("SENSOR_DB_PATH", "sensor_data.db")


@contextmanager
def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS sensor_readings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sensor_id TEXT NOT NULL,
                temperature REAL NOT NULL,
                humidity REAL NOT NULL,
                pressure REAL NOT NULL,
                timestamp TEXT NOT NULL,
                is_anomaly INTEGER NOT NULL,
                anomaly_reason TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_sensor_id
            ON sensor_readings(sensor_id)
        """)


def insert_reading(
    reading: SensorReading,
    is_anomaly: bool,
    anomaly_reason: str,
):
    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO sensor_readings (
                sensor_id,
                temperature,
                humidity,
                pressure,
                timestamp,
                is_anomaly,
                anomaly_reason
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            reading.sensor_id,
            reading.temperature,
            reading.humidity,
            reading.pressure,
            reading.timestamp.isoformat(),
            int(is_anomaly),
            anomaly_reason,
        ))

        row = connection.execute(
            "SELECT * FROM sensor_readings WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()

        return dict(row)


def get_readings(
    sensor_id=None,
    limit=100,
    anomalies_only=False,
):
    query = "SELECT * FROM sensor_readings WHERE 1 = 1"
    parameters = []

    if sensor_id is not None:
        query += " AND sensor_id = ?"
        parameters.append(sensor_id)

    if anomalies_only:
        query += " AND is_anomaly = 1"

    query += " ORDER BY id DESC LIMIT ?"
    parameters.append(limit)

    with get_connection() as connection:
        rows = connection.execute(
            query, parameters
        ).fetchall()

        return [dict(row) for row in rows]


def get_statistics(sensor_id):
    with get_connection() as connection:
        row = connection.execute("""
            SELECT
                COUNT(*) AS total_readings,
                AVG(temperature) AS average_temperature,
                AVG(humidity) AS average_humidity,
                AVG(pressure) AS average_pressure,
                SUM(is_anomaly) AS anomaly_count
            FROM sensor_readings
            WHERE sensor_id = ?
        """, (sensor_id,)).fetchone()

        if row["total_readings"] == 0:
            return None

        return {
            "sensor_id": sensor_id,
            **dict(row),
        }
