+++
title = "SetCraftedAbilityScriptSelectionOverride"
api_version = "101051"
category = "General"
+++

# SetCraftedAbilityScriptSelectionOverride

Sets the script IDs for a specific crafted ability.

## Signature

```lua
SetCraftedAbilityScriptSelectionOverride(craftedAbilityId, primaryScriptId, secondaryScriptId, tertiaryScriptId)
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
| None | None | None |

## Example

```lua
SetCraftedAbilityScriptSelectionOverride(craftedAbilityId, primaryScriptId, secondaryScriptId, tertiaryScriptId)
