+++
title = "FormatTimeMilliseconds"
api_version = "101051"
category = "General"
+++

# FormatTimeMilliseconds

Formats a time value in milliseconds into a localized string based on the specified style, precision, and direction, and returns the formatted string along with the next update time in milliseconds.

## Signature

```lua
FormatTimeMilliseconds(*integer* _timeValueInMilliseconds_, *[TimeFormatStyleCode|#TimeFormatStyleCode]* _formatType_, *[TimeFormatPrecisionCode|#TimeFormatPrecisionCode]* _precisionType_, *[TimeFormatDirectionCode|#TimeFormatDirectionCode]* _direction_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| timeValueInMilliseconds | integer | The time value in milliseconds to format. |
| formatType | [TimeFormatStyleCode|#TimeFormatStyleCode] | The style code for formatting the time. |
| precisionType | [TimeFormatPrecisionCode|#TimeFormatPrecisionCode] | The precision code for the time format. |
| direction | [TimeFormatDirectionCode|#TimeFormatDirectionCode] | The direction code for the time format. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| formattedTimeString | string | The formatted time string. |
| nextUpdateTimeInMilliseconds | integer | The time in milliseconds until the next update is needed. |

## Example

```lua
local formattedTimeString, nextUpdateTimeInMilliseconds = FormatTimeMilliseconds(3600000, TIME_FORMAT_STYLE_SHORT, TIME_FORMAT_PRECISION_SECONDS, TIME_FORMAT_DIRECTION_BACKWARDS)
