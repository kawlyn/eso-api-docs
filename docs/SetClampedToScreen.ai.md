+++
title = "SetClampedToScreen"
api_version = "101051"
category = "General"
+++

# SetClampedToScreen

Sets whether a control is clamped to the screen edges.

## Signature

```lua
SetClampedToScreen(*bool* _clamped_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| clamped | bool | Determines if the control is clamped to the screen edges. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local control = self.control
control:SetClampedToScreen(false)
