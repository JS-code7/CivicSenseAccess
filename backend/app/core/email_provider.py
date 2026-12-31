from __future__ import annotations

import smtplib
from abc import ABC, abstractmethod
from dataclasses import dataclass
from email.message import EmailMessage
import os

import httpx

from app.core.config import get_settings


@dataclass
class EmailResult:
    delivery: str  # "sent" | "unavailable" | "error"
    detail: str


class EmailProvider(ABC):
    name: str = "disabled"

    @property
    @abstractmethod
    def enabled(self) -> bool:
        """Whether this provider is actually configured to deliver email."""

    @abstractmethod
    def send(self, to_email: str, subject: str, text_body: str) -> EmailResult:
        """Send an email or honestly report unavailable/error."""


class DisabledEmailProvider(EmailProvider):
    name = "disabled"

    @property
    def enabled(self) -> bool:
        return False

    def send(self, to_email: str, subject: str, text_body: str) -> EmailResult:
        return EmailResult(
            delivery="unavailable",
            detail="No email provider is configured in this environment (EMAIL_PROVIDER=disabled).",
        )


class ResendEmailProvider(EmailProvider):
    name = "resend"

    def __init__(self, api_key: str, from_email: str) -> None:
        self._api_key = api_key
        self._from_email = from_email

    @property
    def enabled(self) -> bool:
        return bool(self._api_key and self._from_email)

    def send(self, to_email: str, subject: str, text_body: str) -> EmailResult:
        if not self.enabled:
            return EmailResult(delivery="unavailable", detail="RESEND_API_KEY is not configured.")
        try:
            resp = httpx.post(
                "https://api.resend.com/emails",
                headers={"Authorization": f"Bearer {self._api_key}", "Content-Type": "application/json"},
                json={"from": self._from_email, "to": [to_email], "subject": subject, "text": text_body},
                timeout=10.0,
            )
            resp.raise_for_status()
            return EmailResult(delivery="sent", detail="Email accepted by Resend provider.")
        except Exception:
            return EmailResult(delivery="error", detail="Email provider delivery failed. Please try again later.")


class SmtpEmailProvider(EmailProvider):
    name = "smtp"

    def __init__(self, host: str, port: int, user: str, password: str, from_email: str, use_tls: bool = True) -> None:
        self._host = host
        self._port = port
        self._user = user
        self._password = password
        self._from_email = from_email
        self._use_tls = use_tls

    @property
    def enabled(self) -> bool:
        return bool(self._host and self._from_email)

    def send(self, to_email: str, subject: str, text_body: str) -> EmailResult:
        if not self.enabled:
            return EmailResult(delivery="unavailable", detail="SMTP settings are incomplete.")
        try:
            msg = EmailMessage()
            msg["From"] = self._from_email
            msg["To"] = to_email
            msg["Subject"] = subject
            msg.set_content(text_body)
            with smtplib.SMTP(self._host, self._port, timeout=10) as smtp:
                if self._use_tls:
                    smtp.starttls()
                if self._user and self._password:
                    smtp.login(self._user, self._password)
                smtp.send_message(msg)
            return EmailResult(delivery="sent", detail="Email delivered via SMTP relay.")
        except Exception:
            return EmailResult(delivery="error", detail="SMTP delivery failed. Please try again later.")


def get_email_provider() -> EmailProvider:
    settings = get_settings()
    mode = (os.getenv("EMAIL_PROVIDER") or settings.email_provider or "disabled").strip().lower()
    if mode == "resend" and settings.resend_api_key:
        return ResendEmailProvider(settings.resend_api_key, settings.email_from)
    if mode == "smtp" and settings.smtp_host:
        return SmtpEmailProvider(
            host=settings.smtp_host,
            port=settings.smtp_port,
            user=settings.smtp_user,
            password=settings.smtp_password,
            from_email=settings.email_from,
            use_tls=settings.smtp_use_tls,
        )
    return DisabledEmailProvider()
