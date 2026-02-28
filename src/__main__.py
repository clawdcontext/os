"""Entry point for the AI-powered OS runtime."""

import logging

from src.ai.inference import InferenceEngine
from src.kernel.scheduler import AIScheduler, Process

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
logger = logging.getLogger(__name__)


def main() -> None:
    logger.info("Starting AI-Powered OS runtime")

    engine = InferenceEngine(model_name="aios-base")
    engine.load()

    scheduler = AIScheduler()
    scheduler.enqueue(Process(pid=1, name="init", priority=100))
    scheduler.enqueue(Process(pid=2, name="ai-daemon", priority=90))

    while scheduler.queue_length() > 0:
        process = scheduler.next_process()
        if process:
            logger.info("Running process pid=%d name=%s", process.pid, process.name)
            result = engine.predict(f"Optimise process {process.name}")
            logger.info("AI decision: %s", result["response"])

    logger.info("AI-Powered OS runtime finished")


if __name__ == "__main__":
    main()
