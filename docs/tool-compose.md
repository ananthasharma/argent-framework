# Tool-Compose

Tool-Compose is Argent's declarative capability registry.

Each tool definition captures:

- protocol or integration type,
- auth mechanism,
- rate limits,
- data classification,
- redaction requirements,
- compliance tags,
- approval requirements.

The example configuration in [examples/tool-compose.yaml](../examples/tool-compose.yaml) models public, restricted, and confidential capabilities.

The reference loader in [src/argent/compose.py](../src/argent/compose.py) normalizes these definitions into `ToolSpec` records suitable for validation and runtime checks.
