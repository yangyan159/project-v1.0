

import pytest
import tracemalloc

@pytest.fixture(autouse=True)
def memory_check():
    tracemalloc.start()
    yield
    snapshot = tracemalloc.take_snapshot()
    top_stats = snapshot.statistics('lineno')
    print("[内存使用TOP 10]")
    for stat in top_stats[:10]:
        print(stat)