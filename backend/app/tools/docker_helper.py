"""Docker helper (The Architect)."""

DOCKER_TEMPLATE = """When helping with Docker, provide:
1. Clear explanation of the architecture
2. Dockerfile or docker-compose.yml if requested
3. Security best practices (non-root user, minimal image, no secrets in image)
4. Commands to build and run
"""


def build_docker_prompt(user_message: str) -> str:
    return (
        f"{DOCKER_TEMPLATE}\n\n"
        f"User request: {user_message}\n\n"
        "Respond with practical, production-ready guidance."
    )
