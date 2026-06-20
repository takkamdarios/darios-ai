"""Jira ticket generator (Atlassian Strategist)."""

JIRA_TEMPLATE = """Create a Jira-style ticket with this structure:

Title: [concise title]

Description:
[clear description]

Acceptance Criteria:
- [criterion 1]
- [criterion 2]
- [criterion 3]
"""


def build_jira_prompt(user_message: str) -> str:
    return (
        f"{JIRA_TEMPLATE}\n\n"
        f"User request: {user_message}\n\n"
        "Generate the ticket now. Be specific and professional."
    )
