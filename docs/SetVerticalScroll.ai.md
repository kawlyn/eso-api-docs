+++
title = "SetVerticalScroll"
api_version = "101051"
category = "General"
+++

# SetVerticalScroll

Sets the vertical scroll offset of a control.

## Signature

```lua
SetVerticalScroll(layout_measurement offset)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| offset | layout_measurement | The new vertical scroll offset for the control. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local scrollControl = GetControl(1, "MyScroll")
scrollControl:SetVerticalScroll(0)
