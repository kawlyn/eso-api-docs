+++
title = "SetMovable"
api_version = "101051"
category = "General"
+++

# SetMovable

Enables or disables the ability to drag a control.

## Signature

```lua
SetMovable(bool isMovable)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| isMovable | bool | Determines if the control can be dragged. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local control = GetControl(...)
control:SetMovable(true)
control:StartMoving()
