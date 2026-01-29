#!/usr/bin/env python3
"""MCP server for Google Analytics 4 (GA4) - Entry point script."""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import and run the main function
from mcp_server_ga4.main import main

if __name__ == "__main__":
    main()