import argparse
import sys
import os
from config import settings
from controller.train import train
from controller.evaluate import evaluate
from experiments.fixed_time import run_fixed_time

def main():
    parser = argparse.ArgumentParser(description="Traffic RL Project CLI")
    parser.add_argument("mode", choices=["train", "evaluate", "baseline"], help="Mode to run")
    parser.add_argument("--episodes", type=int, default=settings.EPISODES, help="Number of training episodes")

    args = parser.parse_args()

    if 'SUMO_HOME' not in os.environ:
        try:
            import sumo
            os.environ['SUMO_HOME'] = sumo.SUMO_HOME
        except ImportError:
            print("Error: SUMO_HOME not set and eclipse-sumo not found.")
            sys.exit(1)

    if args.mode == "train":
        print(f"Starting training for {args.episodes} episodes...")
        train(settings.SUMO_CONFIG, args.episodes, settings.MODEL_SAVE_PATH)
    elif args.mode == "evaluate":
        print("Starting evaluation...")
        evaluate(settings.SUMO_CONFIG, settings.MODEL_SAVE_PATH)
    elif args.mode == "baseline":
        print("Running fixed-time baseline...")
        run_fixed_time(settings.SUMO_CONFIG)

if __name__ == "__main__":
    main()
