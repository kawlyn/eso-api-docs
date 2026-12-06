+++
title = "IsCraftedAbilityScriptUnlocked"
api_version = "101051"
category = "General"
+++

# IsCraftedAbilityScriptUnlocked

Checks whether a specific crafted ability script is unlocked.

## Signature

```lua
IsCraftedAbilityScriptUnlocked(craftedAbilityScriptId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityScriptId | integer | The ID of the crafted ability script. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUnlocked | bool | True if the script is unlocked, false otherwise. |

## Example

```lua
local scriptId = 12345
local isUnlocked = IsCraftedAbilityScriptUnlocked(scriptId)
