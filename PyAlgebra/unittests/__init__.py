# unittests/__init__.py
import os
import atexit
from algebra.Utility import *
from algebra.Ring import Ring
"""
Usage:

CMD (Windows, via subshell isolation):
cmd /c "set CAS_DEBUG=FULL && set CAS_DEBUG_CRITICAL=1 && set CAS_WARNING=INFO && python -m unittest discover unittests -t ."
cmd /c "set CAS_DEBUG=FULL && set CAS_DEBUG_CRITICAL=1 && set CAS_WARNING=WARNING && python -m unittest discover unittests -t ."
cmd /c "set CAS_DEBUG=NODEBUG && set CAS_DEBUG_CRITICAL=0 && set CAS_WARNING=WARNING && python -m unittest discover unittests -t ."

PowerShell (Windows, auto-cleanup with wildcard):
$env:CAS_DEBUG="FULL"; $env:CAS_DEBUG_CRITICAL="1"; $env:CAS_WARNING="INFO"; python -m unittest discover unittests -t .; Remove-Item env:CAS_*
$env:CAS_DEBUG="FULL"; $env:CAS_DEBUG_CRITICAL="1"; $env:CAS_WARNING="WARNING"; python -m unittest discover unittests -t .; Remove-Item env:CAS_*
$env:CAS_DEBUG="NODEBUG"; $env:CAS_DEBUG_CRITICAL="0"; $env:CAS_WARNING="WARNING"; python -m unittest discover unittests -t .; Remove-Item env:CAS_*

Git Bash / Linux / macOS (POSIX, naturally ephemeral):
CAS_DEBUG=FULL CAS_DEBUG_CRITICAL=1 CAS_WARNING=INFO python -m unittest discover unittests -t .
CAS_DEBUG=FULL CAS_DEBUG_CRITICAL=1 CAS_WARNING=WARNING python -m unittest discover unittests -t .
CAS_DEBUG=NODEBUG CAS_DEBUG_CRITICAL=0 CAS_WARNING=WARNING python -m unittest discover unittests -t .
"""
_DEBUG_LEVEL_MAP = {
	"NODEBUG": DebugLevel.NODEBUG,
	"REPORT":  DebugLevel.DEBUG_REPORT,
	"VERBOSE": DebugLevel.DEBUG_VERBOSE,
	"FULL":    DebugLevel.DEBUG_FULL,
}

_WARNING_LEVEL_MAP = {
	"INFO":    WarningLevel.INFO,
	"WARNING": WarningLevel.WARNING,
	"ALERT":   WarningLevel.ALERT,
	"FATAL":   WarningLevel.FATAL,
}

# Read debug level from environment variable (defaults to DEBUG_FULL for test suites)
_level_name = os.environ.get("CAS_DEBUG", "REPORT").strip().upper()
_debug_level = _DEBUG_LEVEL_MAP.get(_level_name, DebugLevel.DEBUG_REPORT)

# Read critical flag from environment variable (defaults to False)
_critical_raw = os.environ.get("CAS_DEBUG_CRITICAL", "0").strip().lower()
_debug_critical = _critical_raw in ("1", "true", "yes", "on")

# Read warning level from environment variable (defaults to WARNING for test suites)
_level_name = os.environ.get("CAS_WARNING", "WARNING").strip().upper()
_warning_level = _WARNING_LEVEL_MAP.get(_level_name, WarningLevel.WARNING)

SetDebugLevel(_debug_level, _debug_critical)
SetWarningLevel(_warning_level)

def _print_cache_telemetry():
	"""Prints global Ring promotion cache telemetry after all unit tests complete."""
	cache = Ring._TOP_LEVEL_PROMOTE_CACHE
	total = cache.hits + cache.misses
	hit_rate = (cache.hits / total * 100.0) if total > 0 else 0.0
	print(f"\n[CACHE TELEMETRY] Hits: {cache.hits}, Misses: {cache.misses}, "
		  f"Total: {total}, Hit Rate: {hit_rate:.2f}%, Pool Size: {len(cache)}/{cache.capacity}")

atexit.register(_print_cache_telemetry)