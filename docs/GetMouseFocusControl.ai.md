+++
title = "GetMouseFocusControl"
api_version = "101051"
category = "General"
+++

# GetMouseFocusControl

Returns the control that currently has mouse input focus.

## Signature

```lua
GetMouseFocusControl()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mouseFocusControl | object | The control currently receiving mouse input focus. |

## Example

```lua
local focusedControl = WINDOW_MANAGER:GetMouseFocusControl() or WINDOW_MANAGER:GetMouseOverControl()
if focusedControl == GuiRoot then
    -- Logic to handle root focus
end
