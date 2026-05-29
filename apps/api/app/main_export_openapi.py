import json
import sys
from pathlib import Path

from app.main import app


def default_output_path() -> Path:
    return Path(__file__).resolve().parents[3] / "contracts" / "openapi.json"


def main() -> None:
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else default_output_path()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(app.openapi(), indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
