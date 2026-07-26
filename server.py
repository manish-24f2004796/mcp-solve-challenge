import hashlib
import os

from mcp.server.fastmcp import FastMCP, Context


# Create the MCP server
mcp = FastMCP("Exam Challenge Server")


REGISTERED_EMAIL = "24f2004796@ds.study.iitm.ac.in"


@mcp.tool()
async def solve_challenge(ctx: Context) -> str:
    """
    Solve the exam challenge using the X-Exam-Challenge HTTP header.
    """

    # Read the current HTTP request headers
    request = ctx.request_context.request

    challenge = request.headers.get("X-Exam-Challenge")

    # The challenge must be present
    if not challenge:
        raise ValueError("Missing X-Exam-Challenge header")

    # Normalize the registered email
    normalized_email = REGISTERED_EMAIL.strip().lower()

    # Build the exact string required by the assignment
    message = f"{challenge}:{normalized_email}"

    # Calculate SHA-256
    digest = hashlib.sha256(
        message.encode("utf-8")
    ).hexdigest()

    # Return only the first 16 lowercase hexadecimal characters
    return digest[:16]


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))

    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=port
    )
