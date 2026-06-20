"""Risk Lighthouse — command and action safety analysis."""

import re

from app.core.models import SecurityCheckResponse

HIGH_RISK_PATTERNS: list[tuple[str, str]] = [
    (r"Remove-Item\s+.*-Recurse\s+.*-Force", "Recursive forced deletion via PowerShell"),
    (r"rm\s+-rf\s+/", "Recursive root deletion"),
    (r"del\s+/f\s+/s\s+/q", "Silent forced directory deletion"),
    (r"format\s+[a-z]:", "Drive format command"),
    (r"Invoke-Expression\s*\(", "Dynamic code execution (Invoke-Expression)"),
    (r"iex\s*\(", "Dynamic code execution alias (iex)"),
    (r"Start-Process\s+.*-Verb\s+RunAs", "Elevation to administrator"),
    (r"reg\s+delete", "Registry deletion"),
    (r"shutdown\s+/", "System shutdown command"),
    (r"curl\s+.*\|\s*(bash|sh|powershell|iex)", "Piped remote execution"),
    (r"wget\s+.*\|\s*(bash|sh|powershell|iex)", "Piped remote execution"),
    (r"chmod\s+777", "Overly permissive file permissions"),
    (r"DROP\s+TABLE", "SQL table deletion"),
    (r"TRUNCATE\s+TABLE", "SQL data wipe"),
]

MEDIUM_RISK_PATTERNS: list[tuple[str, str]] = [
    (r"Set-ExecutionPolicy\s+Unrestricted", "Relaxed PowerShell execution policy"),
    (r"npm\s+install\s+-g", "Global package installation"),
    (r"pip\s+install\s+.*--user", "User-level Python package install"),
    (r"docker\s+run\s+.*--privileged", "Privileged Docker container"),
    (r"ssh\s+.*@", "Remote SSH connection"),
]


def analyze_command(command: str) -> SecurityCheckResponse:
    reasons: list[str] = []
    level = "low"

    for pattern, reason in HIGH_RISK_PATTERNS:
        if re.search(pattern, command, re.I):
            reasons.append(reason)
            level = "high"

    if level != "high":
        for pattern, reason in MEDIUM_RISK_PATTERNS:
            if re.search(pattern, command, re.I):
                reasons.append(reason)
                level = "medium"

    risky = level in ("high", "medium")
    if level == "high":
        recommendation = (
            "Do not execute without manual review. "
            "I recommend a safe analysis first."
        )
    elif level == "medium":
        recommendation = "Review this command carefully before proceeding."
    else:
        recommendation = "No significant risk patterns detected."

    return SecurityCheckResponse(
        risky=risky,
        level=level,
        reasons=reasons,
        recommendation=recommendation,
    )


def message_requests_execution(message: str) -> bool:
    triggers = ("run this", "execute", "run the script", "run command", "powershell", "bash ")
    lower = message.lower()
    return any(t in lower for t in triggers)
