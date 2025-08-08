import requests
from typing import Any, Dict, List


class CatFactsClient:
    BASE_URL = "https://catfact.ninja"

    def __init__(self) -> None:
        pass

    def get_random_fact(self) -> str:
        resp = requests.get(f"{self.BASE_URL}/fact", timeout=5)
        resp.raise_for_status()  
        payload: Dict[str, Any] = resp.json()
        if "fact" not in payload:
            raise RuntimeError("Unexpected API response format")
        return payload["fact"]

    def get_facts(self, limit: int = 3) -> List[str]:
        resp = requests.get(
            f"{self.BASE_URL}/facts", params={"limit": limit}, timeout=5
        )
        resp.raise_for_status()
        payload: Dict[str, Any] = resp.json()
        data = payload.get("data", [])
        return [item.get("fact", "") for item in data]

    def get_breeds(self, limit: int = 5) -> List[str]:
        resp = requests.get(
            f"{self.BASE_URL}/breeds", params={"limit": limit}, timeout=5
        )
        resp.raise_for_status()
        payload: Dict[str, Any] = resp.json()
        breeds = payload.get("data", [])
        return [b.get("breed", "") for b in breeds]
