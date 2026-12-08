
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Raaz Archive AI Assistant")


@mcp.tool()
def channel_info() -> str:
    """Get information about the Raaz Archive YouTube channel."""
    return """
    Channel: Raaz Archive

    Content Categories:
    - Science and Technology
    - Business and Companies
    - CEOs and Entrepreneurs
    - Pakistan History
    - World Mysteries

    Language: Pakistani Urdu

    Style: Documentary, informative and engaging.
    """


@mcp.tool()
def video_ideas(topic: str) -> str:
    """Create research directions and video ideas for a given topic."""
    return f"""
    Create 10 unique YouTube documentary ideas about: {topic}

    For each idea provide:
    - Catchy Urdu title
    - Interesting opening hook
    - Main research questions
    - Suggested documentary angle

    Avoid fabricated facts and copied content.
    """


@mcp.tool()
def script_outline(topic: str, duration: int = 8) -> str:
    """Create a documentary script outline in Pakistani Urdu."""
    return f"""
    Prepare a {duration}-minute documentary outline
    about {topic} for Raaz Archive.

    Include:
    - Powerful opening
    - Historical background
    - Important facts and evidence
    - Main story
    - Conclusion

    Use simple Pakistani Urdu.
    Mark facts that need verification.
    """


@mcp.tool()
def thumbnail_prompt(topic: str) -> str:
    """Create a YouTube thumbnail design prompt."""
    return f"""
    Design a highly engaging 16:9 YouTube documentary
    thumbnail about {topic}.

    Use realistic cinematic visuals,
    strong contrast and a clear focal subject.
    Keep Urdu thumbnail text short and readable.
    """


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
