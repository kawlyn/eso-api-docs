+++
title = "FormatIntegerWithDigitGrouping"
api_version = "101051"
category = "Group & Instance"
+++

# FormatIntegerWithDigitGrouping

Formats an integer by inserting a delimiter string at specified intervals based on a digit group size.

## Signature

```lua
FormatIntegerWithDigitGrouping(*integer* _number_, *string* _delimiter_, *integer* _digitGroupSize_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| number | integer | The integer value to format. |
| delimiter | string | The string to insert between digit groups. |
| digitGroupSize | integer | The number of digits between each delimiter. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| formattedNumber | string | The formatted string with delimiters inserted. |

## Example

```lua
local amount = 1234567
local result = FormatIntegerWithDigitGrouping(amount, ",", 3)
-- result is "1,234,567"
