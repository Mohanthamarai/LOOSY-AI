# Filesystem operations

## Purpose

Explain the registered file operations and their policy boundary.

## Supported surface

The source contains tools for selected read, write, list, search, copy, move and delete operations. `backend/app/tools/file_tools.py` implements capability-facing operations; `backend/app/security/filesystem.py` provides path/workspace checks. Calls pass through the registry and ToolGateway.

## Inputs and outputs

Inputs are paths and operation parameters. The service returns operation status or file/list/search data, subject to tool schema and policy. Invalid paths, denied locations and operating-system errors are failure cases.

## Security considerations

The filesystem capability is policy scoped and is not an unrestricted shell. Do not infer that all paths are accessible. Confirm the allowed workspace/root and action risk before documenting a specific operation as permitted. Never include local files or sensitive output in public docs.
