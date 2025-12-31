#!/usr/bin/env python3
"""
Simple wrapper to run openapi-generator-cli with predefined arguments
for generating the ClashPerk API client.

Supports both npm-installed CLI and direct JAR execution.
"""

import os
import subprocess
import sys
import urllib.request
from pathlib import Path

# OpenAPI Generator version and JAR URL
# See https://github.com/OpenAPITools/openapi-generator/releases for versions
GENERATOR_VERSION = "7.10.0"
JAR_FILENAME = f"openapi-generator-cli-{GENERATOR_VERSION}.jar"
JAR_URL = f"https://repo1.maven.org/maven2/org/openapitools/openapi-generator-cli/{GENERATOR_VERSION}/{JAR_FILENAME}"


def download_jar(jar_path: Path) -> bool:
    """Download the OpenAPI Generator JAR file.

    Args:
        jar_path: Path where the JAR should be saved

    Returns:
        True if download succeeded, False otherwise
    """
    print(f"Downloading OpenAPI Generator JAR from {JAR_URL}...")
    try:
        urllib.request.urlretrieve(JAR_URL, jar_path)
        print(f"Downloaded to {jar_path}")
        return True
    except Exception as e:
        print(f"Failed to download JAR: {e}")
        return False


def find_generator() -> tuple[list[str], str]:
    """Find the OpenAPI Generator executable.

    Returns:
        Tuple of (base command list, method description)
    """
    # Try npm CLI first
    try:
        result = subprocess.run(
            ["openapi-generator-cli", "version"],
            capture_output=True,
            timeout=10,
        )
        if result.returncode == 0:
            return (["openapi-generator-cli"], "npm CLI")
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass

    # Try JAR in current directory
    jar_path = Path(__file__).parent / JAR_FILENAME
    if jar_path.exists():
        return (["java", "-jar", str(jar_path)], f"JAR ({jar_path.name})")

    # Download JAR
    print("OpenAPI Generator CLI not found, downloading JAR...")
    if download_jar(jar_path):
        return (["java", "-jar", str(jar_path)], f"JAR ({jar_path.name})")

    raise RuntimeError("Could not find or download OpenAPI Generator")


def generate_client(input_file: str, output_dir: str, package_name: str) -> bool:
    """Run openapi-generator-cli with specified arguments.

    Args:
        input_file: Path to the OpenAPI spec file
        output_dir: Directory to output the generated code
        package_name: Name of the generated Python package

    Returns:
        True if generation succeeded, False otherwise
    """
    try:
        base_cmd, method = find_generator()
    except RuntimeError as e:
        print(f"Error: {e}")
        print("\nTo fix this, either:")
        print("  1. Install Node.js and run: npm install @openapitools/openapi-generator-cli -g")
        print("  2. Ensure Java is installed (detected: checking...)")
        try:
            subprocess.run(["java", "-version"], capture_output=True, check=True)
            print("     Java is available - JAR download should work")
        except (FileNotFoundError, subprocess.CalledProcessError):
            print("     Java not found - install Java 11+ or Node.js")
        return False

    print(f"Using OpenAPI Generator via {method}")

    cmd = [
        *base_cmd,
        "generate",
        "-i",
        input_file,
        "-g",
        "python",
        "--package-name",
        package_name,
        "--skip-validate-spec",
        "--global-property",
        "modelTests=false",
        "--global-property",
        "apiTests=false",
        "-o",
        output_dir,
        "--additional-properties",
        f"packageVersion=1.0.0,projectName={package_name}",
    ]

    print(f"Running: {' '.join(cmd)}")

    try:
        subprocess.run(cmd, check=True)
        print("Client generated successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Generation failed with exit code {e.returncode}")
        return False


def main() -> None:
    """Main entry point."""
    # Change to generator directory for relative paths
    os.chdir(Path(__file__).parent)

    # Define generation arguments
    input_file = "openapi.json"
    output_dir = "../"
    package_name = "clashperkapi"

    success = generate_client(input_file, output_dir, package_name)

    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main()
