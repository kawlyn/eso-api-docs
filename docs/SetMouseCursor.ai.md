+++
title = "SetMouseCursor"
api_version = "101051"
category = "General"
+++

# SetMouseCursor

Sets the visual appearance of the mouse cursor to the specified type.

## Signature

```lua
SetMouseCursor(*[MouseCursorType|#MouseCursorType]* _cursorType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cursorType | [MouseCursorType|#MouseCursorType] | The type of mouse cursor to display. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
WINDOW_MANAGER:SetMouseCursor(MOUSE_CURSOR_UI_HAND)
