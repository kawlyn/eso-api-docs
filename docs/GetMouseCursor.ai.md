+++
title = "GetMouseCursor"
api_version = "101051"
category = "General"
+++

# GetMouseCursor

Returns the currently set mouse cursor type.

## Signature

```lua
GetMouseCursor()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cursorType | MouseCursorType | The currently set mouse cursor type. |

## Example

```lua
if WINDOW_MANAGER:GetMouseCursor() == MOUSE_CURSOR_ROTATE then
    WINDOW_MANAGER:SetMouseCursor(MOUSE_CURSOR_DO_NOT_CARE)
end
