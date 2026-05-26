import asyncio
import argparse
from src.AeroTracker.orchestrator import AeroTracker

def main():
    parser = argparse.ArgumentParser(description="Autonomous UAV Vision-Based Target Tracking & Following System")
    parser.add_argument("--config", type=str, default="config/default.yaml", help="Path to config file")
    args = parser.parse_args()

    agent = AeroTracker(config_path=args.config)
    
    try:
        asyncio.run(agent.run())
    except KeyboardInterrupt:
        print("\nInterrupted by user. Exiting...")

if __name__ == "__main__":
    main()
