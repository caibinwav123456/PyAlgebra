# unittests/__init__.py
import os
from algebra.Utility import DebugLevel, SetDebugLevel
"""
Usage:

CMD:
set "CAS_DEBUG=FULL" && set "CAS_DEBUG_CRITICAL=1" && python -m unittest discover unittests -t .
set "CAS_DEBUG=NODEBUG" && set "CAS_DEBUG_CRITICAL=0" && python -m unittest discover unittests -t .

PowerShell:
$env:CAS_DEBUG="FULL"; $env:CAS_DEBUG_CRITICAL="1"; python -m unittest discover unittests -t .
$env:CAS_DEBUG="NODEBUG"; $env:CAS_DEBUG_CRITICAL="0"; python -m unittest discover unittests -t .

Git Bash / Linux:
CAS_DEBUG=FULL CAS_DEBUG_CRITICAL=1 python -m unittest discover unittests -t .
CAS_DEBUG=NODEBUG CAS_DEBUG_CRITICAL=0 python -m unittest discover unittests -t .
"""
_DEBUG_LEVEL_MAP = {
	"NODEBUG": DebugLevel.NODEBUG,
	"REPORT":  DebugLevel.DEBUG_REPORT,
	"VERBOSE": DebugLevel.DEBUG_VERBOSE,
	"FULL":    DebugLevel.DEBUG_FULL,
}

# Read debug level from environment variable (defaults to DEBUG_FULL for test suites)
_level_name = os.environ.get("CAS_DEBUG", "FULL").strip().upper()
_debug_level = _DEBUG_LEVEL_MAP.get(_level_name, DebugLevel.DEBUG_FULL)

# Read critical flag from environment variable (defaults to False)
_critical_raw = os.environ.get("CAS_DEBUG_CRITICAL", "0").strip().lower()
_debug_critical = _critical_raw in ("1", "true", "yes", "on")

SetDebugLevel(_debug_level, _debug_critical)