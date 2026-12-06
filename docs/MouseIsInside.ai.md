+++
title = "MouseIsInside"
api_version = "101051"
category = "General"
+++

# MouseIsInside

Checks if the mouse cursor is inside a specific rectangular area relative to the given control.

## Signature

```lua
MouseIsInside(*object* _control_, *number* _leftOffset_, *number* _topOffset_, *number* _rightOffset_, *number* _bottomOffset_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| control | object | The control to check. |
| leftOffset | number | The left offset of the area. |
| topOffset | number | The top offset of the area. |
| rightOffset | number | The right offset of the area. |
| bottomOffset | number | The bottom offset of the area. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInside | bool | True if the mouse is inside the specified area, false otherwise. |

## Example

```lua
local control = GetControl(1, "MyControl")
if MouseIsInside(control, 0, 0, 100, 100) then
    print("Mouse is inside the control")
end
