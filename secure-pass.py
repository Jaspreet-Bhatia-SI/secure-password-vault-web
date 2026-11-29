"""Compatibility launcher forwarding Streamlit execution to app.py."""

import pathlib
import runpy

runpy.run_path(str(pathlib.Path(__file__).with_name("app.py")), run_name="__main__")
