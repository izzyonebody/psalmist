"""
Minimal backend.workers.musicgen_worker
This is a placeholder so the worker can import the module and run.
Replace with your real implementation later.
"""
import logging
import time

logger = logging.getLogger("musicgen_worker")

def initialize(config=None):
    logger.info("musicgen_worker initialized with config: %s", config)

def process_job(job):
    logger.info("processing job: %s", job)
    # simulate work
    time.sleep(1)
    return {"status": "done", "job": job}
