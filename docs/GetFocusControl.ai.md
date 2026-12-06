+++
title = "GetFocusControl"
api_version = "101051"
category = "General"
+++

# GetFocusControl

Returns the control object that currently has focus.

## Signature

```lua
GetFocusControl()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| focusControl | object | The control object that currently has focus. |

## Example

```lua
local focusEdit = WINDOW_MANAGER:GetFocusControl()
if focusEdit then
    if not MouseIsOver(focusEdit) then
        focusEdit:LoseFocus()
    end
end
