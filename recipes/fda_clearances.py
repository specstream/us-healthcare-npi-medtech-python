"""FDA medical device clearances and approvals: 510(k) and PMA decisions with device, applicant, product code, class and review panel.

    python recipes/fda_clearances.py
    python recipes/fda_clearances.py --list /data/fda-clearances/panel/orthopedic
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/fda-clearances', ['Decision date', 'Number', 'Pathway', 'Device name', 'Applicant', 'Panel', 'Applicant state'])
