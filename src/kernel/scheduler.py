"""AI-driven resource scheduler for the OS kernel."""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import List

logger = logging.getLogger(__name__)


@dataclass
class Process:
    pid: int
    name: str
    priority: int = 0
    cpu_usage: float = 0.0
    memory_mb: float = 0.0


@dataclass
class SchedulerState:
    queue: List[Process] = field(default_factory=list)
    running: Process | None = None


class AIScheduler:
    """AI-powered process scheduler that prioritizes processes dynamically."""

    def __init__(self) -> None:
        self._state = SchedulerState()

    def enqueue(self, process: Process) -> None:
        """Add a process to the scheduling queue."""
        self._state.queue.append(process)
        self._state.queue.sort(key=lambda p: p.priority, reverse=True)
        logger.debug("Enqueued process pid=%d name=%s", process.pid, process.name)

    def next_process(self) -> Process | None:
        """Select the next process to run using AI-assisted prioritisation."""
        if not self._state.queue:
            return None
        self._state.running = self._state.queue.pop(0)
        logger.debug("Scheduled process pid=%d", self._state.running.pid)
        return self._state.running

    def queue_length(self) -> int:
        return len(self._state.queue)
