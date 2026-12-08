

import os
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "Raaz Archive AI Assistant",
    stateless_http=True
)


@mcp.tool()
def channel_info() -> str:
    """Get information about Raaz Archive."""
    return """
    Channel: Raaz Archive
    Categories:
    - Science and Technology
    - Business and Companies
    - CEOs and Entrepreneurs
    - Pakistan History
    - World Mysteries

    Language: Pakistani Urdu
    Style: Documentary and informative
    """


@mcp.tool()
def video_ideas(topic: str) -> str:
    """Generate documentary video ideas."""
    return f"""
    Generate 10 unique YouTube documentary ideas about {topic}.
    Include Urdu titles, opening hooks and research questions.
    Do not invent facts or copy other creators.
    """


@mcp.tool()
def script_outline(topic: str, duration: int = 8) -> str:
    """Create a documentary script outline."""
    return f"""
    Create a {duration}-minute documentary outline about {topic}.
    Include opening, background, verified facts,
    main story and conclusion.
    Use simple Pakistani Urdu.
    Mark facts requiring verification.
    """


@mcp.tool()
def thumbnail_prompt(topic: str) -> str:
    """Generate a YouTube thumbnail design prompt."""
    return f"""
    Create a realistic cinematic 16:9 YouTube thumbnail
    about {topic}.
    Use strong contrast and a clear focal subject.
    Keep Urdu text short and readable.
    """


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "10000"))
    )
