import pytest
from cat_facts_client_human.client import CatFactsClient


@pytest.fixture
def client() -> CatFactsClient:
    return CatFactsClient()


def test_random_fact(client: CatFactsClient) -> None:
    fact = client.get_random_fact()
    assert isinstance(fact, str)
    assert len(fact) > 0


def test_multiple_facts(client: CatFactsClient) -> None:
    facts = client.get_facts(limit=2)
    assert isinstance(facts, list)
    assert len(facts) == 2
    assert all(isinstance(f, str) for f in facts)


def test_breeds(client: CatFactsClient) -> None:
    breeds = client.get_breeds(limit=3)
    assert isinstance(breeds, list)
    assert len(breeds) == 3
    assert all(isinstance(b, str) for b in breeds)
