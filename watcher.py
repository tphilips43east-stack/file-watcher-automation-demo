"""File-watcher automation demo.

Watches ./inbox/ for new files, runs a handler, moves them to ./processed/.
Swap the handler for any real automation: OCR, LLM call, transcription, etc.
"""
import shutil
import time
from datetime import datetime, timezone
from pathlib import Path

from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer


INBOX = Path("./inbox")
PROCESSED = Path("./processed")
LOG = Path("./watcher.log")


def log(msg: str) -> None:
    line = f"{datetime.now(timezone.utc).isoformat()} {msg}"
    print(line)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def handle(path: Path) -> None:
    """Default handler: log + timestamp-rename + move to processed/."""
    if not path.exists() or path.is_dir():
        return

    size = path.stat().st_size
    log(f"ARRIVED {path.name} ({size} bytes)")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    new_name = f"{stamp}__{path.name}"
    dest = PROCESSED / new_name

    shutil.move(str(path), str(dest))
    log(f"MOVED   {path.name} -> {dest}")


class InboxHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        # Small delay so the writing process can finish flushing.
        time.sleep(0.2)
        handle(Path(event.src_path))


def main() -> None:
    INBOX.mkdir(exist_ok=True)
    PROCESSED.mkdir(exist_ok=True)

    observer = Observer()
    observer.schedule(InboxHandler(), str(INBOX), recursive=False)
    observer.start()
    log(f"WATCHING {INBOX.resolve()}")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        log("STOPPED")
    observer.join()


if __name__ == "__main__":
    main()
