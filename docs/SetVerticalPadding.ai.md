+++
title = "SetVerticalPadding"
api_version = "101051"
category = "General"
+++

# SetVerticalPadding

Sets the vertical padding of a control to a specified value.

## Signature

```lua
SetVerticalPadding(number paddingY)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| paddingY | number | The amount of vertical padding to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local tooltip = WINDOW_MANAGER:CreateTopOnScreenControl("Tooltip")
tooltip:SetVerticalPadding(0)
