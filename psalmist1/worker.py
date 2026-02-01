# worker.py
import logging
import signal
import sys
import time
from threading import Event

LOG_FILE = "worker.log"
ERR_FILE = "worker.err"
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, mode="a", encoding="utf-8"),
        logging.StreamHandler(sys.stdout),
    ],
)

logger = logging.getLogger("psalmist_worker")
stop_event = Event()

def handle_signal(signum, frame):
    logger.info("Received signal %s, shutting down", signum)
    stop_event.set()

signal.signal(signal.SIGINT, handle_signal)
signal.signal(signal.SIGTERM, handle_signal)

def initialize():
    logger.info("Initializing worker")
    try:
        # from backend.workers import musicgen_worker
        pass
    except Exception:
        logger.exception("Failed to import backend modules")
        raise

def do_work_iteration():
    try:
        logger.info("Heartbeat: worker alive")
        time.sleep(5)
    except Exception:
        logger.exception("Unhandled exception during work iteration")

def main():
    try:
        initialize()
    except Exception:
        logger.exception("Initialization failed, exiting")
        with open(ERR_FILE, "a", encoding="utf-8") as f:
            f.write("Initialization failed\n")
        sys.exit(1)

    logger.info("Worker started")
    try:
        while not stop_event.is_set():
            do_work_iteration()
    except Exception:
        logger.exception("Worker crashed unexpectedly")
        raise
    finally:
        logger.info("Worker stopping, cleaning up")

if __name__ == "__main__":
    main()
