+++
title = "SetCraftedAbilityScript"
api_version = "101051"
category = "General"
+++

# SetCraftedAbilityScript

Sets the script IDs and display flags for a crafted ability tooltip.

## Signature

```lua
SetCraftedAbilityScript(craftedAbilityId, craftedAbilityScriptId, primaryScriptId, secondaryScriptId, tertiaryScriptId, displayFlags)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |
| craftedAbilityScriptId | integer | The ID of the crafted ability script. |
| primaryScriptId | integer | The ID of the primary script. |
| secondaryScriptId | integer | The ID of the secondary script. |
| tertiaryScriptId | integer | The ID of the tertiary script. |
| displayFlags | [ScribingTooltipDisplayFlags|#ScribingTooltipDisplayFlags] | The flags determining how the tooltip displays. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
AbilityTooltip:SetCraftedAbilityScript(craftedAbilityId, scriptData:GetId(), primaryScriptId, secondaryScriptId, tertiaryScriptId, ScribingTooltipDisplayFlags.None)
