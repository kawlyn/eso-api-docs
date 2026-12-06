+++
title = "CanSpinPreviewCharacter"
api_version = "101051"
category = "General"
+++

# CanSpinPreviewCharacter

Checks if the preview character can be spun based on mouse interaction and cursor state.

## Signature

```lua
CanSpinPreviewCharacter()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| showHiddenGear | bool | Indicates whether the preview character can be spun. |

## Example

```lua
if control.mouseInside and CanSpinPreviewCharacter() and GetCursorContentType() == MOUSE_CONTENT_EMPTY then
    control.canRotate = true
    WINDOW_MANAGER:SetMouseCursor(MOUSE_CURSOR_ROTATE)
end
