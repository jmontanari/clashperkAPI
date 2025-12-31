#!/usr/bin/env python3
"""
Download the OpenAPI specification from ClashPerk API.

This script fetches the latest OpenAPI spec from the ClashPerk API
documentation endpoint and saves it locally for code generation.
"""

import asyncio

import aiohttp


async def download_openapi_spec(url: str, output_file: str) -> None:
    """Download the OpenAPI spec from the given URL.

    Args:
        url: The URL to download the spec from
        output_file: The local file path to save the spec to
    """
    headers = {
        "Accept": "application/json",
    }

    async with aiohttp.ClientSession() as session:
        async with session.get(url, headers=headers) as response:
            response.raise_for_status()

            content = await response.read()

            with open(output_file, "wb") as file:
                file.write(content)

            print(f"OpenAPI spec downloaded successfully to {output_file}")


async def main() -> None:
    """Main entry point."""
    # ClashPerk OpenAPI spec URL
    openapi_url = "https://api.clashperk.com/docs/json"

    # Output file for the downloaded OpenAPI spec
    openapi_file = "openapi.json"

    # Download the OpenAPI spec
    await download_openapi_spec(openapi_url, openapi_file)


if __name__ == "__main__":
    asyncio.run(main())
