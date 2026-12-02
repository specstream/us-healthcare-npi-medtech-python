"""US home health agencies from Medicare records: ownership, star rating, timely start of care and preventable hospitalizations.

    python recipes/home_health.py
    python recipes/home_health.py --list /data/home-health/state/florida/for-profit
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/home-health', ['Name', 'City', 'State', 'Ownership', 'Stars', 'Timely start of care', 'Certified'])
