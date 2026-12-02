"""US hospitals from Medicare records: type, star rating, emergency services, HAC payment cuts and excess readmissions.

    python recipes/hospitals.py
    python recipes/hospitals.py --list /data/hospitals/state/texas/excess-readmissions
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/hospitals', ['Name', 'City', 'State', 'Type', 'Stars', 'Emergency', 'HAC payment cut'])
