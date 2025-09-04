from app import app  # The FastAPI app
from setup import setup_logging

from fastapi_mcp import FastApiMCP

setup_logging()

# Add MCP server to the FastAPI app
mcp = FastApiMCP(app)

# Mount the MCP server to the FastAPI app
mcp.mount_http()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
# manual deploy command:
# gcloud run deploy f7dc46eeeb-workm-aging-staging-mcp --region=us-east1 --source .
# https://staging.workmate.com/ai/mcp