+++
title = "CompareControlVisualOrder"
api_version = "101051"
category = "General"
+++

# CompareControlVisualOrder

Compares two controls to determine their visual order.

## Signature

```lua
CompareControlVisualOrder(*object* _controlA_, *object* _controlB_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| controlA | object | None |
| controlB | object | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| order | integer | None |

## Example

```lua
local currentControl = self.inputControls[index]
if WINDOW_MANAGER:CompareControlVisualOrder(control, currentControl) >= 0 then
    table.insert(self.inputObjects, index + 1, object)
end
