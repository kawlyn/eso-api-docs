+++
title = "IsCraftedAbilityScriptCompatibleWithSelections"
api_version = "101051"
category = "General"
+++

# IsCraftedAbilityScriptCompatibleWithSelections

Checks if a specific script is compatible with the currently selected primary, secondary, and tertiary scripts for a crafted ability.

## Signature

```lua
IsCraftedAbilityScriptCompatibleWithSelections(*integer* _checkScriptId_, *integer* _craftedAbilityId_, *integer* _selectedPrimaryScriptId_, *integer* _selectedSecondaryScriptId_, *integer* _selectedTertiaryScriptId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| checkScriptId | integer | The script ID to check for compatibility. |
| craftedAbilityId | integer | The ID of the crafted ability. |
| selectedPrimaryScriptId | integer | The ID of the selected primary script. |
| selectedSecondaryScriptId | integer | The ID of the selected secondary script. |
| selectedTertiaryScriptId | integer | The ID of the selected tertiary script. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCompatible | bool | True if the script is compatible with the selections, false otherwise. |

## Example

```lua
local isCompatible = IsCraftedAbilityScriptCompatibleWithSelections(scriptId, abilityId, primaryId, secondaryId, tertiaryId)
