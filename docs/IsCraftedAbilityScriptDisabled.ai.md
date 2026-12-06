+++
title = "IsCraftedAbilityScriptDisabled"
api_version = "101051"
category = "General"
+++

# IsCraftedAbilityScriptDisabled

Checks whether a specific crafted ability script is disabled.

## Signature

```lua
IsCraftedAbilityScriptDisabled(*integer* _craftedAbilityScriptId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityScriptId | integer | The ID of the crafted ability script to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isDisabled | bool | True if the script is disabled, false otherwise. |

## Example

```lua
local isDisabled = IsCraftedAbilityScriptDisabled(scriptId)
