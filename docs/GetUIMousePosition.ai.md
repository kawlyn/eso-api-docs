+++
title = "GetUIMousePosition"
api_version = "101051"
category = "General"
+++

# GetUIMousePosition

Returns the current X and Y coordinates of the mouse cursor relative to the UI.

## Signature

```lua
GetUIMousePosition()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| x | number | The X coordinate of the mouse cursor. |
| y | number | The Y coordinate of the mouse cursor. |

## Example

```lua
local x, y = GetUIMousePosition()
if x ~= self.mouseCursorX or y ~= self.mouseCursorY then
    self.mouseCursorX, self.mouseCursorY = x, y
end
