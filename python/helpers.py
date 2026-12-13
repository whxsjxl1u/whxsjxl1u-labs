"""Tiny helpers used in my notes."""

from __future__ import annotations


def chunked(items: list[str], size: int) -> list[list[str]]:
    """Split a list into fixed-size chunks (last chunk may be shorter)."""
    if size <= 0:
        raise ValueError("size must be positive")
    return [items[i:i + size] for i in range(0, len(items), size)]


def slugify(text: str) -> str:
    out, prev_dash = [], False
    for ch in text.lower().strip():
        if ch.isalnum():
            out.append(ch)
            prev_dash = False
        elif not prev_dash:
            out.append("-")
            prev_dash = True
    return "".join(out).strip("-")
