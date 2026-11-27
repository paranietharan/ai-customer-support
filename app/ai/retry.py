import logging
import re
import time
from typing import Callable, TypeVar

from pydantic_ai.exceptions import ModelRateLimitError

logger = logging.getLogger(__name__)

T = TypeVar("T")


def run_with_rate_limit_retry(fn: Callable[[], T], max_retries: int = 5) -> T:
    """Run a callable with backoff retry on ModelRateLimitError (HTTP 429)."""
    for attempt in range(max_retries):
        try:
            return fn()
        except ModelRateLimitError as e:
            if attempt == max_retries - 1:
                raise
            delay = e.retry_after
            if not delay:
                match = re.search(r"retry in (\d+(\.\d+)?)s", str(e))
                delay = float(match.group(1)) + 1.0 if match else 20.0 * (attempt + 1)
            else:
                delay = delay + 1.0
            logger.warning(
                "Gemini rate limit hit (attempt %d/%d). Pausing for %.1fs before retry...",
                attempt + 1,
                max_retries,
                delay,
            )
            time.sleep(delay)
