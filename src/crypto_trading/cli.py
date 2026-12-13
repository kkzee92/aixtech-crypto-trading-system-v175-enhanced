"""CLI for demo runs (v175)."""
import argparse
from .data import generate_synthetic_data
from .strategies import generate_signals
from .security import AuditLog, redact_secrets

def main():
    parser = argparse.ArgumentParser(description="AIxTech Crypto Trading Info System v175")
    parser.add_argument("command", choices=["demo"])
    parser.add_argument("--asset-class", default="major")
    args = parser.parse_args()
    audit = AuditLog()
    if args.command == "demo":
        df = generate_synthetic_data(asset_class=args.asset_class)
        signals = generate_signals(df, args.asset_class)
        print(f"Generated {len(signals)} signals for {args.asset_class}")
        if signals:
            print(redact_secrets(str(signals[-1])))
        audit.log({"action": "demo_run", "asset_class": args.asset_class, "signals": len(signals)})
        print(f"Audit Merkle root: {audit.merkle_root()}")

if __name__ == "__main__":
    main()
