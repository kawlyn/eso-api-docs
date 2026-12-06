+++
title = "GetActionBindingInfo"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetActionBindingInfo

Retrieves the key code and modifier keys for a specific action binding slot.

## Signature

```lua
GetActionBindingInfo(luaindex layerIndex, luaindex categoryIndex, luaindex actionIndex, luaindex bindingIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| layerIndex | luaindex | The layer index of the action. |
| categoryIndex | luaindex | The category index of the action. |
| actionIndex | luaindex | The index of the action. |
| bindingIndex | luaindex | The index of the binding slot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keyCode | KeyCode | The primary key code. |
| mod1 | KeyCode | The first modifier key code. |
| mod2 | KeyCode | The second modifier key code. |
| mod3 | KeyCode | The third modifier key code. |
| mod4 | KeyCode | The fourth modifier key code. |

## Example

```lua
local layerIndex, categoryIndex, actionIndex = GetActionIndicesFromName("ActionName")
for bindingIndex = 1, GetMaxBindingsPerAction() do
    local key, mod1, mod2, mod3, mod4 = GetActionBindingInfo(layerIndex, categoryIndex, actionIndex, bindingIndex)
    if key ~= KEY_INVALID then
        -- Logic to handle the key and modifiers
    end
end
