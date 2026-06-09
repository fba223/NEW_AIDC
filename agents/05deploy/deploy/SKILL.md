---
name: deploy
description: Deploy the designed AI workflow solution to real Microsoft Azure resources through Azure MCP, with preflight checks, cost and permission boundaries, and structured deployment outputs.
---

# Deploy Skill

Deploy the designed AI workflow solution to real Microsoft Azure resources through Azure MCP.

This is not a local static preview step.

## Inputs

Read these artifacts when present:

- `artifacts/cards.json`
- `artifacts/solution.json`
- `artifacts/architecture_spec.md`
- `artifacts/deck_outline.md`
- `prototype/index.html`

The solution JSON is the primary source for products, services, data flow, and deployment intent.

## Required Preflight

Before creating, updating, or deleting paid cloud resources, confirm:

- Azure subscription
- Azure region
- Resource group
- Resource naming prefix or convention
- Allowed Azure services
- Cost boundary or budget expectation
- Permission boundary
- Whether prototype hosting is required

If any required deployment boundary is missing, do not deploy. Write `artifacts/deployment_plan.md` with assumptions and open questions, then ask for clarification using `NEED_USER_INPUT`.

## Deployment Rules

- Prefer Azure MCP tools for all Azure resource operations.
- Do not write secrets, API keys, connection strings, tokens, or credentials into repo files.
- Use managed identity or secret references where possible.
- Keep resources scoped to the confirmed resource group and region.
- Do not delete or mutate unrelated Azure resources.
- If a requested Azure service is unavailable or blocked by permission, record it in `manual_actions_required`.
- If deployment cannot proceed safely, produce a plan instead of guessing.

## Outputs

Produce:

- `artifacts/deployment_plan.md`
- `artifacts/deployment.json`
- `artifacts/deployment_url.txt` only when a usable endpoint exists

`artifacts/deployment.json` should use this shape:

```json
{
  "deployment_status": "planned | deployed | blocked | partial",
  "azure_subscription": "string",
  "resource_group": "string",
  "region": "string",
  "azure_resources": [
    {
      "name": "string",
      "type": "string",
      "purpose": "string",
      "status": "string"
    }
  ],
  "endpoints": [],
  "credentials_handling_notes": [],
  "deployment_logs_summary": [],
  "manual_actions_required": [],
  "cost_notes": [],
  "assumptions": []
}
```
