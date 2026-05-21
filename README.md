# file-watcher-automation-demo

Tiny Python file-watcher: drop a file into `inbox/`, a handler fires, the file gets moved to `processed/` with a timestamp and a log entry. Standalone, single file, single dependency.

## Why

Most real-world automation starts the same way: something lands somewhere, do something with it, move it on. Transcripts, invoices, screenshots, voice memos, webhook payloads. This is the smallest useful version of that pattern.

Swap the handler for whatever you need: OCR, LLM extraction, transcription, an API call, a notification.

## Install

    pip install watchdog

## Run

    python watcher.py

Then drop any file into `./inbox/`. The handler runs, the file moves to `./processed/`, and a line gets appended to `./watcher.log`.

## What the default handler does

- Logs the file name, size, and arrival timestamp
- Prepends a UTC timestamp to the filename
- Moves the file to `./processed/`

## Swap in your own handler

Edit `handle(path)` in `watcher.py`. The function gets the file path. Everything else stays the same.

## Notes

- Uses `watchdog` (cross-platform file system events, native on macOS via FSEvents).
- Single file, no framework. Easy to read in 5 minutes.
- Not production-hardened — no retries, no dedupe, no atomic moves. Add those as needed.

## Part of

The Nexus AI stack: https://github.com/tphilips43east-stack/nexus-ai-stack
