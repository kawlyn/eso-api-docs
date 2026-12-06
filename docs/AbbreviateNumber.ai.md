+++
title = "AbbreviateNumber"
api_version = "101051"
category = "General"
+++

# AbbreviateNumber

Returns a shortened numeric value and a suffix string based on the input number and precision settings.

## Signature

```lua
AbbreviateNumber(integer number, NumberAbbreviationPrecision precision, bool useUppercaseSuffix, bool roundToZero)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| number | integer | The number to abbreviate. |
| precision | [NumberAbbreviationPrecision|#NumberAbbreviationPrecision] | The precision level for the abbreviation. |
| useUppercaseSuffix | bool | Whether to use uppercase suffixes. |
| roundToZero | bool | Whether to round the result to zero. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abbreviatedValue | number | The numeric part of the abbreviation. |
| suffix | string | The text suffix for the abbreviation. |

## Example

```lua
local amount = 1500
local precision = NUMBER_ABBREVIATION_PRECISION_TENTHS
local useUppercaseSuffix = true
local roundToZero = false

local shortAmount, suffix = AbbreviateNumber(amount, precision, useUppercaseSuffix, roundToZero)
print(shortAmount .. suffix)
