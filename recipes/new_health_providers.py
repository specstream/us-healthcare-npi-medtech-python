"""New US health care providers from NPPES: every NPI issued in the last 12 months, with type, credential, specialty, taxonomy and practice city. The national page links one list per state and specialty; this recipe opens California.

    python recipes/new_health_providers.py
    python recipes/new_health_providers.py --list /data/new-health-providers/state/texas/specialty/family-nurse-practitioner
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/new-health-providers/state/california', ['NPI issued', 'Type', 'Name', 'Credential', 'Specialty', 'City', 'State'])
