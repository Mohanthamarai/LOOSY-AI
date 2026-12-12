# Browser automation

## Purpose

Describe the Playwright-backed browser operation path and its controls.

## Components and flow

The browser controller/capabilities call the browser automation service, which manages a Playwright browser/session and page operations. Browser policy constrains destinations/actions. Inspection and preview routes are present for form-related workflows; consequential submissions can require approval through the central gateway.

References: `backend/app/services/browser_automation.py`, `backend/app/services/browser_policy.py`, `backend/app/security/browser.py`, `backend/app/agents/browser_controller.py`, and `backend/app/api/browser.py`.

## Inputs and outputs

Inputs include a URL or a named browser operation and relevant page/form parameters. Outputs include browser status, tab/page details, extracted information, preview or operation result. Errors include invalid/blocked URL, browser unavailable, navigation/selector errors and site challenges.

## Dependencies and limitations

Playwright and browser binaries must be available. CAPTCHA, MFA, dynamic page behavior and site policy can block unattended work. A preview route is not proof of successful final submission. Source status: implemented with runtime caveats.
