+++
title = "IsCraftedAbilityScriptActive"
api_version = "101051"
category = "General"
+++

# IsCraftedAbilityScriptActive

Checks whether a specific script is currently active for a crafted ability.

## Signature

```lua
IsCraftedAbilityScriptActive(*integer* _craftedAbilityId_, *integer* _craftedAbilityScriptId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |
| craftedAbilityScriptId | integer | The ID of the script to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isActive | bool | True if the script is active, false otherwise. |

## Example

```lua
local isActive = IsCraftedAbilityScriptActive(12345, 67890)
