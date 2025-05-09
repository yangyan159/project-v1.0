

import pytest
from common.api_session import ApiSession

@pytest.fixture(scope='session')
def api_session():
    return ApiSession()