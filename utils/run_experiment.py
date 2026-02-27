import argparse
import subprocess
import os
import sys


def run_gnn_cms(args):
    script_path = os.path.join(
        "E2E_GNN_CMS_Anthony_Song",
        "train.py"
    )

    if not os.path.exists(script_path):
        print(f"Training script not found at {script_path}")
        sys.exit(1)

    command = [
        sys.executable,
        script_path,
        "--epochs", str(args.epochs),
    ]

    subprocess.run(command)


MODEL_REGISTRY = {
    "gnn_cms": run_gnn_cms,
}


def main():
    parser = argparse.ArgumentParser(
        description="Unified Experiment Runner"
    )

    parser.add_argument(
        "--model",
        type=str,
        required=True,
        help="Model name (e.g., gnn_cms)",
    )

    parser.add_argument(
        "--epochs",
        type=int,
        default=10,
        help="Number of epochs",
    )

    args = parser.parse_args()

    model_name = args.model.lower()

    if model_name in MODEL_REGISTRY:
        MODEL_REGISTRY[model_name](args)
    else:
        print("Supported models:")
        for model in MODEL_REGISTRY:
            print(f"- {model}")
        sys.exit(1)


if __name__ == "__main__":
    main()