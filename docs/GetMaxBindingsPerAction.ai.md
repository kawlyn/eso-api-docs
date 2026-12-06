+++
title = "GetMaxBindingsPerAction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetMaxBindingsPerAction

Returns the maximum number of key bindings that can be assigned to a single action.

## Signature

```lua
GetMaxBindingsPerAction()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxNumBindings | integer | The maximum number of bindings per action. |

## Example

```lua
local maxBindings = GetMaxBindingsPerAction()
for bindingIndex = 1, maxBindings do
    local key = GetActionBindingInfo(layerIndex, categoryIndex, actionIndex, bindingIndex)
    if key ~= KEY_INVALID then
        -- Process binding
    end
end
