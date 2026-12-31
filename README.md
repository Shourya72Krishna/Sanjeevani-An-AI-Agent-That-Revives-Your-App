# Phase 1
    docker compose up -d --build
    curl -i http://localhost:8000/health      # 200
    python chaos/inject.py redis_down
    curl -i http://localhost:8000/health      # 503
    python chaos/reset.py                     # wait a few seconds, then 200
Also try: app_crash, bad_host
