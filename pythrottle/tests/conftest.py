import sys

import pytest

try:
    import uvloop
except ImportError:  # pragma: no cover - uvloop is not available on Windows
    uvloop = None


@pytest.hookimpl(tryfirst=True)
def pytest_asyncio_loop_factories(config, item):
    """Run async tests on uvloop when it is available (non-Windows)."""
    if uvloop is None or sys.platform == "win32":  # pragma: no cover
        return None  # Fall back to pytest-asyncio's default event loop
    return {"uvloop": uvloop.new_event_loop}
