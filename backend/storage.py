"""Redis-first storage with an in-memory fallback."""

from __future__ import annotations

import json

from .config import REDIS_URL

try:
    import redis
except ImportError:
    redis = None


TELEMETRY_KEY = "opspulse:telemetry"
INCIDENTS_KEY = "opspulse:incidents"
MAX_STORED_RECORDS = 5000

MEMORY_TELEMETRY: list[dict] = []
MEMORY_INCIDENTS: list[dict] = []
_REDIS_CLIENT = None


def _get_redis_client():
    global _REDIS_CLIENT
    if redis is None:
        return None

    if _REDIS_CLIENT is None:
        _REDIS_CLIENT = redis.from_url(
            REDIS_URL,
            decode_responses=True,
            socket_connect_timeout=0.2,
            socket_timeout=0.2,
        )

    try:
        _REDIS_CLIENT.ping()
        return _REDIS_CLIENT
    except Exception:
        return None


def is_redis_connected() -> bool:
    return _get_redis_client() is not None


def _save_list_to_redis(key: str, records: list[dict]) -> bool:
    client = _get_redis_client()
    if client is None:
        return False

    try:
        pipeline = client.pipeline()
        pipeline.delete(key)
        if records:
            pipeline.rpush(key, *[json.dumps(record) for record in records])
            pipeline.ltrim(key, -MAX_STORED_RECORDS, -1)
        pipeline.execute()
        return True
    except Exception:
        return False


def _get_list_from_redis(key: str, limit: int) -> list[dict] | None:
    client = _get_redis_client()
    if client is None:
        return None

    try:
        raw_records = client.lrange(key, -limit, -1)
        return [json.loads(record) for record in raw_records]
    except Exception:
        return None


def save_telemetry(records: list[dict]) -> None:
    if _save_list_to_redis(TELEMETRY_KEY, records):
        return

    MEMORY_TELEMETRY.clear()
    MEMORY_TELEMETRY.extend(records[-MAX_STORED_RECORDS:])


def get_telemetry(limit: int = 200) -> list[dict]:
    limit = max(1, limit)
    redis_records = _get_list_from_redis(TELEMETRY_KEY, limit)
    if redis_records is not None:
        return redis_records
    return MEMORY_TELEMETRY[-limit:]


def save_incidents(incidents: list[dict]) -> None:
    if _save_list_to_redis(INCIDENTS_KEY, incidents):
        return

    MEMORY_INCIDENTS.clear()
    MEMORY_INCIDENTS.extend(incidents[-MAX_STORED_RECORDS:])


def get_incidents(limit: int = 100) -> list[dict]:
    limit = max(1, limit)
    redis_incidents = _get_list_from_redis(INCIDENTS_KEY, limit)
    if redis_incidents is not None:
        return redis_incidents
    return MEMORY_INCIDENTS[-limit:]


def get_storage_status() -> str:
    return "connected" if is_redis_connected() else "fallback_memory"
