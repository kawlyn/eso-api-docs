+++
title = "GetDesiredHeight"
api_version = "101051"
category = "General"
+++

# GetDesiredHeight

Returns the desired height of a control.

## Signature

```lua
GetDesiredHeight()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| height | number | The desired height of the control. |

## Example

```lua
local height = control:GetDesiredHeight()
control:SetHeight(height)
