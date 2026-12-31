import json
from pathlib import Path

import redis
from fastapi import FastAPI, HTTPException

cfg = json.loads(Path("/config/app.json").read_text()) if Path("/config/app.json").exists() else {}
r = redis.Redis(host=cfg.get("redis_host", "redis"), port=cfg.get("redis_port", 6379),
                socket_connect_timeout=1, socket_timeout=1)
app = FastAPI()


@app.get("/health")
def health():
    try:
        r.set("health", "ok", ex=30)
        r.get("health")
    except redis.RedisError as e:
        print(f"ERROR redis: {e}", flush=True)
        raise HTTPException(503, str(e))
    return {"status": "ok"}


@app.get("/items")
def items():
    try:
        return {"views": r.incr("cache:views")}
    except redis.RedisError as e:
        print(f"ERROR redis: {e}", flush=True)
        raise HTTPException(503, str(e))
