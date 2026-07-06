import pytest

from ai import AIClient, Message


@pytest.mark.asyncio
async def test_client_creation():
    client = AIClient(api_key="test-key", model="gpt-4o")
    assert client._model == "gpt-4o"
