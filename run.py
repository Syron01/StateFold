"""StateFold single-command launcher."""
import argparse
import os
import uvicorn


def main():
    parser = argparse.ArgumentParser(description="Start StateFold Engine")
    parser.add_argument("--host", default=os.environ.get("STATEFOLD_HOST", "127.0.0.1"))
    parser.add_argument("--port", type=int, default=int(os.environ.get("STATEFOLD_PORT", "7870")))
    parser.add_argument(
        "--engine",
        choices=("instant", "deep"),
        default=os.environ.get("STATEFOLD_ENGINE", "instant"),
        help="instant (<20ms, 0 MB VRAM) or deep (local LLM with safe pre-fold)",
    )
    parser.add_argument(
        "--vram",
        choices=("zero", "low", "gpu"),
        default=os.environ.get("STATEFOLD_VRAM_MODE", "zero"),
        help="VRAM profile if deep mode is used: zero (0 MB), low (~450 MB), gpu (~2.2 GB)",
    )
    args = parser.parse_args()
    os.environ["STATEFOLD_ENGINE"] = args.engine
    os.environ["STATEFOLD_VRAM_MODE"] = args.vram
    os.environ["STATEFOLD_HOST"] = args.host
    os.environ["STATEFOLD_PORT"] = str(args.port)

    uvicorn.run("statefold.server.app:app", host=args.host, port=args.port)


if __name__ == "__main__":
    main()
