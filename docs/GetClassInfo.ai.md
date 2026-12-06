+++
title = "GetClassInfo"
api_version = "101051"
category = "General"
+++

# GetClassInfo

Retrieves information about a character class, including IDs, icons for both input methods, and lore text.

## Signature

```lua
GetClassInfo(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the class. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| classId | integer | The ID of the class. |
| lore | string | The lore text of the class. |
| normalIconKeyboard | textureName | The normal icon texture for the class on the keyboard. |
| pressedIconKeyboard | textureName | The pressed icon texture for the class on the keyboard. |
| mouseoverIconKeyboard | textureName | The mouseover icon texture for the class on the keyboard. |
| isSelectable | bool | Whether the class is selectable. |
| ingameIconKeyboard | textureName | The ingame icon texture for the class on the keyboard. |
| ingameIconGamepad | textureName | The ingame icon texture for the class on the gamepad. |
| normalIconGamepad | textureName | The normal icon texture for the class on the gamepad. |
| pressedIconGamepad | textureName | The pressed icon texture for the class on the gamepad. |

## Example

```lua
local classId, _, _, _, _, _, keyboardIcon, gamepadIcon = GetClassInfo(1)
