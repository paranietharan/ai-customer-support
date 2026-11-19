# Customer support email prototype

Preview a proposed acknowledgement offline with `uv run python -m scripts.gmail_check`. The fixture contains a synthetic support question.

For a live read, configure GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET and GOOGLE_REFRESH_TOKEN in a local .env and run `uv run python -m scripts.gmail_check --live`. Sending the reply requires the additional --send flag. OAuth setup uses `uv run python -m scripts.get_refresh_token`. Keep the resulting credentials private.

This prototype implements Gmail access and a fixed acknowledgement. Model-based classification is planned.
