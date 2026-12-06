+++
title = "GetCostToScribeScripts"
api_version = "101051"
category = "General"
+++

# GetCostToScribeScripts

Calculates the ink cost required to scribe the specified scripts for a crafted ability.

## Signature

```lua
GetCostToScribeScripts(craftedAbilityId, primaryScriptId, secondaryScriptId, tertiaryScriptId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |
| primaryScriptId | integer | The ID of the primary script. |
| secondaryScriptId | integer | The ID of the secondary script. |
| tertiaryScriptId | integer | The ID of the tertiary script. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cost | integer | The amount of ink required. |

## Example

```lua
local inkAmount = GetCostToScribeScripts(self:GetSlottedCraftedAbilityId(), primaryScript, secondaryScript, tertiaryScript)
print("Ink cost: " .. inkAmount)
