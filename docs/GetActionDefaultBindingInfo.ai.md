+++
title = "GetActionDefaultBindingInfo"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetActionDefaultBindingInfo

Retrieves the default key binding for a specific action slot, returning the primary key code and up to four modifier keys.

## Signature

```lua
GetActionDefaultBindingInfo(luaindex layerIndex, luaindex categoryIndex, luaindex actionIndex, luaindex bindingIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| layerIndex | luaindex | The index of the keybinding layer. |
| categoryIndex | luaindex | The index of the keybinding category. |
| actionIndex | luaindex | The index of the action. |
| bindingIndex | luaindex | The index of the specific binding slot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keyCode | [KeyCode|#KeyCode] | The primary key code for the default binding. |
| mod1 | [KeyCode|#KeyCode] | The first modifier key for the default binding. |
| mod2 | [KeyCode|#KeyCode] | The second modifier key for the default binding. |
| mod3 | [KeyCode|#KeyCode] | The third modifier key for the default binding. |
| mod4 | [KeyCode|#KeyCode] | The fourth modifier key for the default binding. |

## Example

```lua
local defaultKey, defaultMod1, defaultMod2, defaultMod3, defaultMod4 = GetActionDefaultBindingInfo(1, 1, 1, 1)
