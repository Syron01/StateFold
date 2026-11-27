"""StateFold single-command launcher."""
import argparse
import os
import uvicorn


def main():
    parser = argparse.ArgumentParser(description="Start StateFold AI Engine")
    parser.add_argument("--host", default=os.environ.get("STATEFOLD_HOST", "127.0.0.1"))
    parser.add_argument("--port", type=int, default=int(os.environ.get("STATEFOLD_PORT", "7870")))
    parser.add_argument(
        "--vram",
        choices=("low", "zero", "fast"),
        default=os.environ.get("STATEFOLD_VRAM_MODE", "low"),
        help="VRAM profile: low (~700 MB VRAM, default), zero (0 MB VRAM CPU), fast (~2 GB VRAM GPU)",
    )
    args = parser.parse_args()
    os.environ["STATEFOLD_VRAM_MODE"] = args.vram
    os.environ["STATEFOLD_HOST"] = args.host
    os.environ["STATEFOLD_PORT"] = str(args.port)

    uvicorn.run("statefold.server.app:app", host=args.host, port=args.port)


if __name__ == "__main__":
    main()
