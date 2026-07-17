from dataclasses import dataclass


@dataclass
class Investor:

    id: int

    name: str

    platform: str

    username: str

    enabled: bool = True

    created_at: str = None