"""Shared helpers for the odoo-sow skill."""
import os
import re

DEFAULT_MASTER = os.path.expanduser(
    "~/Desktop/SOW-Skill/Master Canned Responses Sheet.xlsx")
MASTER_SHEET = "v20 Revised Responses"
SOW_SHEET = "1. SOW"
HEADER_FILL = "FF714B67"      # purple section header
SUBHEADER_FILL = "FF017E84"   # teal "Implementation Questions" row
SUBSECTION_FILL = "FF9B8194"  # pink sub-section (Subscriptions, Rental, POS...)
GREEN = "FFB6D7A8"            # flag colour for rows needing review


def norm(s):
    s = str(s or "").lower()
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def fill_of(cell):
    try:
        if cell.fill is not None and cell.fill.fill_type:
            return cell.fill.fgColor.rgb
    except AttributeError:
        pass
    return None
