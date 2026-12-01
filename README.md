# Ticketpilot

From the `capstone/ticketpilot` directory, install the package and run it:

```sh
uv sync
uv run python -m ticketpilot.main
```

You can also use `uv run ticketpilot`.

Run the module with `-m` so Python can resolve the `ticketpilot` package imports.
The program loads `data/emails.json` relative to the project directory.
