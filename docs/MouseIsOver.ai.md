+++
title = "MouseIsOver"
api_version = "101051"
category = "General"
+++

# MouseIsOver

Checks whether the mouse cursor is currently located within the specified bounds of the given control.

## Signature

```lua
MouseIsOver(control, leftOffset, topOffset, rightOffset, bottomOffset)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| control | object | The control to check. |
| leftOffset | number | The left offset. |
| topOffset | number | The top offset. |
| rightOffset | number | The right offset. |
| bottomOffset | number | The bottom offset. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isOver | bool | True if the mouse is over the specified area, false otherwise. |

## Example

```lua
if MouseIsOver(buttonControl) then
    -- Handle mouse over
end
