+++
title = "IsPointInside"
api_version = "101051"
category = "General"
+++

# IsPointInside

Checks if a specific point is inside a control's bounds.

## Signature

```lua
IsPointInside(layout_measurement x, layout_measurement y, layout_measurement:nilable leftOffset, layout_measurement:nilable topOffset, layout_measurement:nilable rightOffset, layout_measurement:nilable bottomOffset)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| x | layout_measurement | The x-coordinate of the point to test. |
| y | layout_measurement | The y-coordinate of the point to test. |
| leftOffset | layout_measurement:nilable | The left offset of the control bounds. |
| topOffset | layout_measurement:nilable | The top offset of the control bounds. |
| rightOffset | layout_measurement:nilable | The right offset of the control bounds. |
| bottomOffset | layout_measurement:nilable | The bottom offset of the control bounds. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInside | bool | True if the point is inside the control bounds, false otherwise. |

## Example

```lua
local cursorX, cursorY = GetUIMousePosition()
if control:IsPointInside(cursorX, cursorY) then
    -- Handle mouse over
end
