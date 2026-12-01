from pathlib import Path
import pickle
import sys


ROOT_DIR = Path(__file__).resolve().parents[1]
BACKEND_DIR = ROOT_DIR / "backend"

if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from simple_model import SimpleCarPriceModel


MODEL_PATH = BACKEND_DIR / "model.pkl"


def main():
    model = SimpleCarPriceModel()

    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)

    print(f"Saved model to {MODEL_PATH}")


if __name__ == "__main__":
    main()
