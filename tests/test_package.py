import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import testing_5


def test_version_is_defined():
    assert testing_5.__version__ == "0.1.0"
