+++
title = "GetBindingIndicesFromKeys"
api_version = "101051"
category = "General"
+++

# GetBindingIndicesFromKeys

Returns the category, action, and binding indices associated with a specific key combination and layer.

## Signature

```lua
GetBindingIndicesFromKeys(luaindex layerIndex, [KeyCode|#KeyCode] keyCode, [KeyCode|#KeyCode] mod1, [KeyCode|#KeyCode] mod2, [KeyCode|#KeyCode] mod3, [KeyCode|#KeyCode] mod4)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| layerIndex | luaindex | The layer index to search for the key binding. |
| keyCode | [KeyCode|#KeyCode] | The primary key code to check. |
| mod1 | [KeyCode|#KeyCode] | The first modifier key code to check. |
| mod2 | [KeyCode|#KeyCode] | The second modifier key code to check. |
| mod3 | [KeyCode|#KeyCode] | The third modifier key code to check. |
| mod4 | [KeyCode|#KeyCode] | The fourth modifier key code to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex:nilable | The category index of the binding, or nil if not found. |
| actionIndex | luaindex:nilable | The action index of the binding, or nil if not found. |
| bindingIndex | luaindex:nilable | The binding index of the binding, or nil if not found. |

## Example

```lua
local categoryIndex, actionIndex, bindingIndex = GetBindingIndicesFromKeys(layerIndex, key, mod1, mod2, mod3, mod4)
if categoryIndex and actionIndex and bindingIndex then
    -- The key combination is currently bound to an action
end
