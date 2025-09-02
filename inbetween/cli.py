import argparse
import sys
from pathlib import Path
from . import timing as timing_mod

def interp_cmd(args: argparse.Namespace) -> int:
    shotdir = Path(args.input)
    outdir = Path(args.output)
    outdir.mkdir(parents=True, exist_ok=True)

    print("[interp] starting…")
    print(f"  input      : {shotdir}")
    print(f"  timing     : {args.timing}")
    print(f"  out        : {outdir}")
    print(f"  between    : {args.between}")
    print(f"  backend    : {args.backend}")
    print(f"  edge-snap  : {args.edge_snap}")

    t = timing_mod.load_timing(Path(args.timing))
    print(f"  fps        : {t.fps}")
    print(f"  spans      : {len(t.panels)}")

    print("[interp] stub complete — pipeline not implemented yet.")
    return 0

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="inbetween", description="AI Pencil Test — Mode A VFI pipeline")
    sub = p.add_subparsers(dest="cmd", required=True)
    p_interp = sub.add_parser("interp", help="Interpolate inbetweens for a shot")
    p_interp.add_argument("--in", dest="input", required=True, help="Shot folder containing frames/")
    p_interp.add_argument("--timing", required=True, help="timing.json path")
    p_interp.add_argument("--out", dest="output", required=True, help="Output folder")
    p_interp.add_argument("--between", default="auto", help="auto or integer")
    p_interp.add_argument("--backend", default="torch", choices=["torch","ncnn"])
    p_interp.add_argument("--edge-snap", dest="edge_snap", type=float, default=0.35)
    p_interp.set_defaults(func=interp_cmd)
    return p

def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)

if __name__ == "__main__":
    sys.exit(main())
