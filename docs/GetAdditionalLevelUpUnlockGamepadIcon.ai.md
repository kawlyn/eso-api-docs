+++
title = "GetAdditionalLevelUpUnlockGamepadIcon"
api_version = "101051"
category = "General"
+++

# GetAdditionalLevelUpUnlockGamepadIcon

Returns the gamepad icon texture name for a specific additional level-up unlock.

## Signature

```lua
GetAdditionalLevelUpUnlockGamepadIcon(*integer* _level_, *luaindex* _unlockIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level of the unlock. |
| unlockIndex | luaindex | The index of the additional unlock. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| gamepadIcon | textureName | The gamepad icon texture name for the unlock. |

## Example

```lua
local icon = GetAdditionalLevelUpUnlockGamepadIcon(level, index)
