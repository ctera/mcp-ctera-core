import os
import sys
import argparse
from .sse import run_server
from .tools import mcp


REQUIRED_ENVS = {
    "ctera.mcp.core.settings.scope": ("user", "admin"),
    "ctera.mcp.core.settings.host": None,
    "ctera.mcp.core.settings.user": None,
    "ctera.mcp.core.settings.password": None,
}

def check_env_vars():
    errors = []
    for key, allowed in REQUIRED_ENVS.items():
        val = os.getenv(key)
        if val is None:
            errors.append(f"Missing environment variable: {key}")
        elif allowed and val not in allowed:
            errors.append(f"Invalid value for {key}: {val}. Allowed: {allowed}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

def main():
    if len(sys.argv) < 2:
        print("Usage: mcp-ctera-core [io|sse] [options]", file=sys.stderr)
        sys.exit(1)

    mode = sys.argv[1].lower()
    if mode not in ("io", "sse"):
        print("First argument must be 'io' or 'sse'", file=sys.stderr)
        sys.exit(1)

    check_env_vars()

    if mode == "io":
        mcp.run(transport='stdio')
    else:  # sse mode
        parser = argparse.ArgumentParser(description="SSE Mode")
        parser.add_argument("--host", default="0.0.0.0", help="Host to bind (default: 0.0.0.0)")
        parser.add_argument("--port", default=8000, type=int, help="Port to bind (default: 8000)")
        args = parser.parse_args(sys.argv[2:])
        run_server(args.host, args.port)


if __name__ == "__main__":
    main()
