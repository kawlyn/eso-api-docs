+++
title = "SetMinMax"
api_version = "101051"
category = "General"
+++

# SetMinMax

Sets the minimum and maximum values for a status bar control.

## Signature

```lua
SetMinMax(number aMin, number aMax)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| aMin | number | The minimum value for the status bar. |
| aMax | number | The maximum value for the status bar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local maxCharges = 100
local leftBar = WINDOW_MANAGER:CreateControl("MyControl", parent, CT_BACKDROP)
leftBar:SetMinMax(0, maxCharges)
