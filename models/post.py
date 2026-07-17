from dataclasses import dataclass


@dataclass

class Post:

    id: int = None

    investor_id: int = 0

    platform_post_id: str = ""

    posted_at: str = ""

    downloaded_at: str = ""

    text: str = ""

    url: str = ""

    language: str = ""

    likes: int = 0

    reposts: int = 0

    replies: int = 0

    views: int = 0

    hash: str = ""

    deleted: bool = False

    last_seen: str = ""