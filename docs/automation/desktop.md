# Desktop automation

## Purpose

Describe supported desktop/app control as platform-specific capabilities rather than a universal remote-control layer.

## Architecture

The desktop controller resolves an application/action against allowlists and platform adapters, then invokes desktop services. Policy checks and the tool gateway control higher-impact actions. Main references: `backend/app/agents/desktop_controller.py`, `backend/app/services/desktop_control.py`, `backend/app/desktop/`, `backend/app/security/desktop.py` and `backend/app/api/desktop.py`.

## Inputs and outputs

Requests identify an allowed application and operation. Results may include app inventory, action outcome or a structured failure. UI state and timing can affect deterministic automation.

## Security and limitations

The implementation is Windows-oriented and application allowlist dependent. Desktop UI operations are sensitive: approvals and risk policy should be preserved. The research marks full desktop coverage as partial; live behavior across installed apps was not verified.
