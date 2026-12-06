+++
title = "SetBorderThickness"
api_version = "101051"
category = "General"
+++

# SetBorderThickness

Sets the minimum, maximum, and percentage thickness of the border for a control.

## Signature

```lua
SetBorderThickness(layout_measurement min, layout_measurement max, number percent)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| min | layout_measurement | The minimum border thickness. |
| max | layout_measurement | The maximum border thickness. |
| percent | number | The percentage of the border thickness. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
control:SetBorderThickness(2, 4, 0)
