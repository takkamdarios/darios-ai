"""Intent detection and character routing (Skill Compass)."""

import re

from app.core.state import Character

COMPASS_DIRECTIONS: dict[Character, str] = {
    Character.ARCHITECT: "North — DevSecOps",
    Character.ATLASSIAN: "East — Atlassian",
    Character.TEACHER: "South — Teaching",
    Character.SECURITY: "West — Security",
    Character.ASSISTANT: "Center — Personal Assistant",
    Character.CODE: "Code Companion",
    Character.EXECUTIVE: "Executive Advisor",
}

PATTERNS: list[tuple[Character, re.Pattern[str]]] = [
    (
        Character.ATLASSIAN,
        re.compile(
            r"\b(jira|confluence|rovo|servicenow|user story|acceptance criteria|"
            r"sprint|backlog|epic|kanban|monday\.com)\b",
            re.I,
        ),
    ),
    (
        Character.ARCHITECT,
        re.compile(
            r"\b(docker|dockerfile|docker-compose|compose|pipeline|ci/cd|devsecops|"
            r"kubernetes|k8s|api design|architecture|terraform)\b",
            re.I,
        ),
    ),
    (
        Character.SECURITY,
        re.compile(
            r"\b(security|phishing|powershell|script|password|malware|encrypt|"
            r"vulnerability|privacy|risky|safe analysis)\b",
            re.I,
        ),
    ),
    (
        Character.CODE,
        re.compile(
            r"\b(code|debug|refactor|python|javascript|laravel|test|readme|"
            r"github|postman|function|class|bug)\b",
            re.I,
        ),
    ),
    (
        Character.TEACHER,
        re.compile(
            r"\b(teach|lesson|explain|student|child|kid|exercise|gce|"
            r"beginner|simple|bilingual|html/css)\b",
            re.I,
        ),
    ),
    (
        Character.EXECUTIVE,
        re.compile(
            r"\b(meeting|email|career|salary|promotion|presentation|"
            r"negotiation|management|talking points|slide)\b",
            re.I,
        ),
    ),
]


def detect_character(message: str, override: Character | None = None) -> Character:
    if override and override != Character.ASSISTANT:
        return override
    for character, pattern in PATTERNS:
        if pattern.search(message):
            return character
    return Character.ASSISTANT


def needs_council(message: str) -> bool:
    triggers = (
        "should i",
        "connect to",
        "company jira",
        "production",
        "is it safe",
        "recommend",
        "what do you think",
    )
    lower = message.lower()
    return any(t in lower for t in triggers)
