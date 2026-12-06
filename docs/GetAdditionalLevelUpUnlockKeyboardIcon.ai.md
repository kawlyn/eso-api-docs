+++
title = "GetAdditionalLevelUpUnlockKeyboardIcon"
api_version = "101051"
category = "General"
+++

# GetAdditionalLevelUpUnlockKeyboardIcon

Retrieves the texture name for the keyboard icon of an additional level-up unlock.

## Signature

```lua
GetAdditionalLevelUpUnlockKeyboardIcon(*integer* _level_, *luaindex* _unlockIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level of the character. |
| unlockIndex | luaindex | The index of the unlock. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keyboardIcon | textureName | The texture name for the keyboard icon. |

## Example

```lua
local icon = GetAdditionalLevelUpUnlockKeyboardIcon(level, index)
