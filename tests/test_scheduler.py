"""Unit tests for the AI-powered kernel scheduler."""

from src.kernel.scheduler import AIScheduler, Process


def test_enqueue_and_schedule():
    scheduler = AIScheduler()
    p = Process(pid=1, name="init", priority=10)
    scheduler.enqueue(p)
    assert scheduler.queue_length() == 1
    scheduled = scheduler.next_process()
    assert scheduled is not None
    assert scheduled.pid == 1
    assert scheduler.queue_length() == 0


def test_priority_ordering():
    scheduler = AIScheduler()
    low = Process(pid=2, name="low", priority=1)
    high = Process(pid=3, name="high", priority=100)
    scheduler.enqueue(low)
    scheduler.enqueue(high)
    first = scheduler.next_process()
    assert first is not None
    assert first.pid == 3  # high priority runs first


def test_empty_queue_returns_none():
    scheduler = AIScheduler()
    assert scheduler.next_process() is None


def test_default_priority():
    scheduler = AIScheduler()
    p = Process(pid=10, name="default-proc")
    assert p.priority == 0
    scheduler.enqueue(p)
    scheduled = scheduler.next_process()
    assert scheduled is not None
    assert scheduled.priority == 0


def test_queue_length():
    scheduler = AIScheduler()
    for i in range(5):
        scheduler.enqueue(Process(pid=i, name=f"proc-{i}"))
    assert scheduler.queue_length() == 5
