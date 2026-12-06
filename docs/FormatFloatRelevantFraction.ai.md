+++
title = "FormatFloatRelevantFraction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# FormatFloatRelevantFraction

Formats a number into a relevant string representation.

## Signature

```lua
FormatFloatRelevantFraction(*number* _num_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| num | number | The number to format. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| formattedString | string | The formatted string representation of the input number. |

## Example

```lua
local rangeValue = 1500 -- Example value in centimeters
local formattedRange = FormatFloatRelevantFraction(rangeValue / 100)
print(formattedRange)
