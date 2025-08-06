from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="bcp-command-reference",
    version="1.0.0",
    author="BCP Contributors",
    description="Interactive command-line reference for Bash, Command Prompt & PowerShell",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/BCP",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: System Administrators",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: System :: Shells",
        "Topic :: Documentation",
        "Topic :: System :: System Shells",
        "Topic :: Utilities",
    ],
    python_requires=">=3.6",
    install_requires=[
        # No external dependencies - uses only Python standard library
    ],
    entry_points={
        "console_scripts": [
            "bcp=bcp:main",
        ],
    },
    keywords="bash command-prompt powershell reference documentation cli terminal",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/BCP/issues",
        "Source": "https://github.com/yourusername/BCP",
        "Documentation": "https://github.com/yourusername/BCP#readme",
    },
)