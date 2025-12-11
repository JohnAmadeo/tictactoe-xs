#!/usr/bin/env python
"""Setup script for tictactoe-xs package."""

from setuptools import setup, find_packages

setup(
    name="tictactoe-xs",
    version="1.0.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "pydantic>=2.0",
    ],
    python_requires=">=3.10",
    author="TicTacToe Contributors",
    description="A minimal Python implementation of tic-tac-toe",
    keywords="tic-tac-toe game education",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
)
