#!/usr/bin/env python
"""Setup script for tictactoe-xs."""

from setuptools import setup, find_packages

setup(
    name="tictactoe-xs",
    version="1.0.0",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    install_requires=[
        "pydantic>=2.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov>=4.0",
            "mypy>=1.0",
        ],
    },
    python_requires=">=3.10",
)
