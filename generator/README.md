# ClashPerk API Client Generator

This directory contains scripts to generate the ClashPerk API Python client from the OpenAPI specification.

## Prerequisites

1. **Python 3.12+** with `aiohttp` installed:
   ```bash
   pip install aiohttp
   ```

2. **OpenAPI Generator CLI** installed via npm:
   ```bash
   npm install @openapitools/openapi-generator-cli -g
   ```

## Usage

### Step 1: Download the OpenAPI Specification

Run the download script to fetch the latest OpenAPI spec from ClashPerk:

```bash
cd generator
python download_spec.py
```

This will create `openapi.json` in the current directory.

### Step 2: Generate the Client

Run the generator script:

```bash
python generator.py
```

This will generate the Python client in the parent directory (`../clashperkapi/`).

### Step 3: Manual Fixes (if needed)

If the generator reports validation errors, you may need to manually edit `openapi.json` to fix schema issues before regenerating.

Common fixes:
- Adding missing type definitions
- Fixing invalid schema references

## Generated Output

The generator produces:
- `clashperkapi/api/` - API endpoint classes
- `clashperkapi/models/` - Pydantic data models
- `clashperkapi/api_client.py` - HTTP client implementation
- `clashperkapi/configuration.py` - Client configuration

## Regenerating

To update the client when the ClashPerk API changes:

1. Delete the existing `openapi.json`
2. Run `download_spec.py` to get the latest spec
3. Run `generator.py` to regenerate the client
4. Test the updated client
