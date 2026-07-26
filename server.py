import hashlib
import os

from mcp.server.fastmcp import FastMCP, Context
from mcp.server.transport_security import TransportSecuritySettings


REGISTERED_EMAIL = "24f2004796@ds.study.iitm.ac.in"


mcp = FastMCP(
    "Exam Challenge Server",
    transport_security=TransportSecuritySettings(
        allowed_hosts=[
            "mcp-solve-challenge-ypsj.onrender.com"
        ]
    )
)


@mcp.tool()
async def solve_challenge(ctx: Context) -> str:
    request = ctx.request_context.request

    challenge = request.headers.get("X-Exam-Challenge")

    if not challenge:
        raise ValueError("Missing X-Exam-Challenge header")

    normalized_email = REGISTERED_EMAIL.strip().lower()

    message = f"{challenge}:{normalized_email}"

    digest = hashlib.sha256(
        message.encode("utf-8")
    ).hexdigest()

    return digest[:16]


if __name__ == "__main__":
    mcp.settings.host = "0.0.0.0"
    mcp.settings.port = int(os.environ.get("PORT", "8000"))

    mcp.run(transport="streamable-http")
