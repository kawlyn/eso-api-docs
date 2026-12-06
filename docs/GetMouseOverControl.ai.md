+++
title = "GetMouseOverControl"
api_version = "101051"
category = "General"
+++

# GetMouseOverControl

Returns the control currently under the mouse cursor.

## Signature

```lua
GetMouseOverControl()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mouseOverControl | object | The control currently under the mouse cursor, or nil if no control is under the mouse. |

## Example

```lua
local mouseOverControl = WINDOW_MANAGER:GetMouseOverControl()
