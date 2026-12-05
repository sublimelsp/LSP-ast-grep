from __future__ import annotations

from LSP.plugin import run_coroutine
from typing import Any
from typing import Callable
import asyncio


def debounced(f: Callable[[], Any], timeout_ms: int = 0, condition: Callable[[], bool] = lambda: True) -> None:
    async def run() -> None:
        await asyncio.sleep(timeout_ms / 1000.0)
        if condition():
            f()

    run_coroutine(run())
