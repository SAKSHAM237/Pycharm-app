"""Compatibility entry point re-exporting the Iris Dashboard from app.py."""

from app import app, df, run_app, server, update_graph

__all__ = ["app", "df", "run_app", "server", "update_graph"]

if __name__ == "__main__":
    run_app()
