+++
title = "GetDigitGroupingSize"
api_version = "101051"
category = "Group & Instance"
+++

# GetDigitGroupingSize

Returns the number of digits used for grouping in number formatting.

## Signature

```lua
GetDigitGroupingSize()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| digitGroupingSize | integer | The number of digits used for grouping. |

## Example

```lua
local DIGIT_GROUP_REPLACER_THRESHOLD = zo_pow(10, GetDigitGroupingSize())
local CURRENCY_NO_ABBREVIATION_THRESHOLD = zo_pow(10, GetDigitGroupingSize() + 1)
