+++
title = "SetEnabled"
api_version = "101051"
category = "General"
+++

# SetEnabled

Sets the enabled state of a control to true or false.

## Signature

```lua
SetEnabled(bool enable)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| enable | bool | Determines whether the control is enabled or disabled. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local canConfirm = true
self.confirmButton:SetEnabled(canConfirm)
