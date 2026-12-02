"""The section order, shared by the site and email renderers.

Each block is `(kind, argument)`. The renderers only need to know how to turn a
kind into their own markup; the order lives here, so the two outputs cannot
drift apart.
"""
from __future__ import annotations


def section_blocks(issue: dict) -> list[tuple[str, str | None]]:
    regimes = issue.get("regimes", {})
    ai_blocks: list[tuple[str, str | None]]
    if "ai_compute" in regimes:
        ai_blocks = [("regime", "ai_compute")]
    else:  # archive issues 01-05 used two separate AI lanes
        ai_blocks = [("regime", "tech_policy"), ("regime", "ai_agents")]

    if issue.get("layout") == "two_section":
        return [
            ("act", "The big regime changes"),
            *ai_blocks,
            ("across_sources", None),
            ("regime", "deep_dive"),
            ("regime", "geopolitics"),
            ("markets", None),
            ("act", "Smaller stories"),
            ("undercurrent", None),
            ("commodities", None),
            ("wildcard", None),
            ("briefs", None),
            ("subhead", "Tracking the regimes"),
            ("momentum", None),
            ("watchlist", None),
            ("radar", None),
            ("watch_next", None),
        ]

    return [
        ("act", "The tech world"),
        *ai_blocks,
        ("across_sources", None),
        ("undercurrent", None),
        ("act", "The wider world"),
        ("regime", "deep_dive"),
        ("regime", "geopolitics"),
        ("commodities", None),
        ("markets", None),
        ("wildcard", None),
        ("briefs", None),
        ("act", "Tracking the regimes"),
        ("momentum", None),
        ("watchlist", None),
        ("radar", None),
        ("watch_next", None),
    ]
