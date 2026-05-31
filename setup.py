from setuptools import setup, find_packages

setup(
    name="socratic-skills",
    version="1.0.0",
    description="Skills management system for Cursor and GitHub Copilot AI agents",
    author="codes1gn",
    url="https://github.com/codes1gn/socratic-skills",
    packages=find_packages(),
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "sk=skill_manager.cli:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
