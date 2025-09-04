from app import app  # The FastAPI app
from setup import setup_logging

from fastapi_mcp import FastApiMCP


import sentry_sdk

DSN = "" # ADD DSN HERE

sentry_sdk.init(
    dsn=DSN,
    # Add data like request headers and IP for users, if applicable;
    # see https://docs.sentry.io/platforms/python/data-management/data-collected/ for more info
    send_default_pii=True,
    #  performance
    # Set traces_sample_rate to 1.0 to capture 100%
    # of transactions for tracing.
    traces_sample_rate=0.1,
    #  performance
    #  profiling
    # To collect profiles for all profile sessions,
    # set `profile_session_sample_rate` to 1.0.
    # profile_session_sample_rate=1.0,
    # # Profiles will be automatically collected while
    # # there is an active span.
    # profile_lifecycle="trace",
    #  profiling
    #  logs
    # Enable logs to be sent to Sentry
    enable_logs=True,
    #  logs
)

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