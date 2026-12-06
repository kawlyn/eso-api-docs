+++
title = "IsScribableScriptCombinationForCraftedAbility"
api_version = "101051"
category = "General"
+++

# IsScribableScriptCombinationForCraftedAbility

Checks whether a specific combination of script IDs is valid for a given crafted ability.

## Signature

```lua
IsScribableScriptCombinationForCraftedAbility(craftedAbilityId, selectedPrimaryScriptId, selectedSecondaryScriptId, selectedTertiaryScriptId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |
| selectedPrimaryScriptId | integer | The ID of the primary script. |
| selectedSecondaryScriptId | integer | The ID of the secondary script. |
| selectedTertiaryScriptId | integer | The ID of the tertiary script. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isScribableCombination | bool | True if the combination is valid, false otherwise. |

## Example

```lua
local isScribable = IsScribableScriptCombinationForCraftedAbility(craftedAbilityId, primaryScriptId, secondaryScriptId, tertiaryScriptId)
