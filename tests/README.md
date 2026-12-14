# Interface checks

Install Python Playwright and Chromium, start the app or static site locally, then run:

```sh
BASE_URL=http://127.0.0.1:8771 CHROMIUM_PATH=/usr/bin/chromium python tests/ui_smoke.py
```

Checks exercise browser interactions and 360/390/768/1440px layouts. Commerce/task tests explicitly use local sample modes; weather uses a sample forecast and a controlled city-search response. They do not verify a real database or provider connection.
