import argparse
import logging
import time
from batch_predict import run_batch

def main():
    parser = argparse.ArgumentParser(description="Periodic batch prediction")
    parser.add_argument("--interval", type=float, default=300)
    args = parser.parse_args()
    if args.interval <= 0:
        parser.error("interval must be positive")
    logging.basicConfig(level=logging.INFO)
    try:
        while True:
            start = time.monotonic()
            try:
                run_batch()
            except Exception:
                logging.exception("Batch failed; will retry at next interval")
            time.sleep(max(0, args.interval - (time.monotonic() - start)))
    except KeyboardInterrupt:
        print("Scheduler stopped")

if __name__ == "__main__":
    main()
