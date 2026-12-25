from __future__ import annotations


class CivicPulseEngine:
    """Optional notification, quiet-hours, and delivery-state tracking engine."""

    ALLOWED_DELIVERY_STATES = {"scheduled", "requested", "sent", "delivered", "read"}

    def format_notice(self, title: str, body: str, category: str = "general", quiet_hours: bool = False) -> dict:
        return {
            "title": title.strip(),
            "body": body.strip(),
            "category": category,
            "delivery_state": "scheduled" if quiet_hours else "delivered",
            "haptic_only": False,
            "read": False,
        }
