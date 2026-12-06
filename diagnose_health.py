
import asyncio
import time
import urllib.request
import urllib.error
from sqlalchemy import text

from rd_evidence_workspace.api.main import app
from rd_evidence_workspace.db.session import engine


def check_http(path):
    url = f"http://127.0.0.1:8000{path}"
    print(f"\nChecking HTTP: {path}", flush=True)

    start = time.monotonic()

    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            body = response.read().decode()
            elapsed = time.monotonic() - start

            print(f"PASS: HTTP {response.status}", flush=True)
            print(f"Time: {elapsed:.2f}s", flush=True)
            print(f"Response: {body[:300]}", flush=True)

    except Exception as exc:
        elapsed = time.monotonic() - start
        print(f"FAIL: {type(exc).__name__}: {exc}", flush=True)
        print(f"Time: {elapsed:.2f}s", flush=True)


async def check_database():
    print("\nChecking PostgreSQL connection...", flush=True)

    try:
        async with asyncio.timeout(5):
            async with engine.connect() as connection:
                result = await connection.execute(text("SELECT 1"))
                print(f"PASS: Database returned {result.scalar()}", flush=True)

    except Exception as exc:
        print(f"FAIL: {type(exc).__name__}: {exc}", flush=True)


def check_routes():
    print("\nChecking registered API routes...", flush=True)

    for path, methods in app.openapi()["paths"].items():
        print(f"{','.join(methods.keys())}: {path}", flush=True)


async def main():
    print("=" * 50)
    print("R&D EVIDENCE WORKSPACE DIAGNOSTICS")
    print("=" * 50)

    check_routes()

    await check_database()

    print("\nChecking FastAPI HTTP endpoints...", flush=True)

    for path in ["/health", "/", "/health/db", "/openapi.json"]:
        await asyncio.to_thread(check_http, path)

    await engine.dispose()

    print("\nDiagnostics completed.", flush=True)


if __name__ == "__main__":
    asyncio.run(main())

