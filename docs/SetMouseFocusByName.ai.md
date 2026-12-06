+++
title = "SetMouseFocusByName"
api_version = "101051"
category = "General"
+++

# SetMouseFocusByName

Sets the mouse focus to the control with the specified name.

## Signature

```lua
SetMouseFocusByName(string name)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the control to set as the mouse focus. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
WINDOW_MANAGER:SetMouseFocusByName("MyControlName")
