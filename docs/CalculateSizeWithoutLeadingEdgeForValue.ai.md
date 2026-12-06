+++
title = "CalculateSizeWithoutLeadingEdgeForValue"
api_version = "101051"
category = "General"
+++

# CalculateSizeWithoutLeadingEdgeForValue

Calculates the horizontal size of a status bar for a specific value, excluding the leading edge.

## Signature

```lua
CalculateSizeWithoutLeadingEdgeForValue(number value)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| value | number | The value to calculate the size for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mainBarSize | number | The calculated size. |

## Example

```lua
local bar = ZO_StatusBar:New(...)
local value = 50
local offsetX = bar:CalculateSizeWithoutLeadingEdgeForValue(value)
