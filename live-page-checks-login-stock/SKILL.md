---
name: live-page-checks-login-stock
description: Treat a logged out page that shows an item as available as unconfirmed stock when the store checks stock only after sign in or at the deploy or checkout step.
---
# Price and Stock Checks: Logged-In Stock Confirmation

## Confirm stock in the signed-in state

- Treat a logged-out page that shows an item as available as unconfirmed stock when the store checks stock only after sign-in or at the deploy or checkout step.

- Report that read as the public page showing the item as available with stock not confirmed, and do not call the item in stock from that read alone.

- Verify stock in the signed-in state with a live browser task before you report the item as in stock, and name the state you checked in your answer.

- Ask the user to check in a signed-in browser when no signed-in session is available, and keep the item unconfirmed until that check lands.

- Write a restock watch on such a store so each run checks the signed-in deploy or checkout step and not the public product page alone.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Check the store checkout page for a stock line when the product page hides it, and quote the exact line you saw.
