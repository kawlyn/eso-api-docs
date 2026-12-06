+++
title = "GetAdditionalLevelUpUnlockDescription"
api_version = "101051"
category = "General"
+++

# GetAdditionalLevelUpUnlockDescription

Retrieves the description string for an additional level-up unlock.

## Signature

```lua
GetAdditionalLevelUpUnlockDescription(*integer* _level_, *luaindex* _unlockIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The character level. |
| unlockIndex | luaindex | The index of the unlock. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description string for the unlock. |

## Example

```lua
local description = GetAdditionalLevelUpUnlockDescription(level, index)
