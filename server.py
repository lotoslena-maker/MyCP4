"""YouTube Transcript MCP Server."""

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

from fresh_imports import refresh_project_modules

refresh_project_modules()

import functions

from schemas import (
    Transcript,
    TranscriptAnalysis,
    TranscriptSearch
)


mcp = MCPServer("YouTube Transcript MCP")


# ==================================================
# MCP TOOL 1: GET TRANSCRIPT
# ==================================================

@mcp.tool(structured_output=True)
def get_transcript(
    lecture_id: str
) -> Transcript:
    """Retrieve the transcript of lecture ML01.

    Returns the complete lecture text with timestamps.
    Use this tool when reading, summarizing,
    translating or preparing lecture notes.
    """

    try:

        return functions.get_transcript(
            lecture_id
        )

    except ValueError as error:

        raise ToolError(str(error)) from None


# ==================================================
# MCP TOOL 2: ANALYZE TRANSCRIPT
# ==================================================

@mcp.tool(structured_output=True)
def analyze_transcript(
    lecture_id: str
) -> TranscriptAnalysis:
    """Calculate text statistics for lecture ML01.

    Returns duration, segment count, word count,
    unique words, words per minute and repeated words.
    """

    try:

        return functions.analyze_transcript(
            lecture_id
        )

    except ValueError as error:

        raise ToolError(str(error)) from None


# ==================================================
# MCP TOOL 3: SEARCH TRANSCRIPT
# ==================================================

@mcp.tool(structured_output=True)
def search_transcript(
    lecture_id: str,
    keyword: str
) -> TranscriptSearch:
    """Find a single keyword in lecture ML01.

    Returns the number of occurrences,
    matching text segments and timestamps.
    """

    try:

        return functions.search_transcript(
            lecture_id,
            keyword
        )

    except ValueError as error:

        raise ToolError(str(error)) from None


# ==================================================
# START MCP SERVER
# ==================================================

if __name__ == "__main__":

    mcp.run(transport="stdio")
