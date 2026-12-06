+++
title = "FormatTimeSeconds"
api_version = "101051"
category = "General"
+++

# FormatTimeSeconds

Formats a time value in seconds into a string based on style, precision, and direction, returning the formatted string and the time until the next update.

## Signature

```lua
FormatTimeSeconds(*number* _timeValueInSeconds_, *[TimeFormatStyleCode|#TimeFormatStyleCode]* _formatType_, *[TimeFormatPrecisionCode|#TimeFormatPrecisionCode]* _precisionType_, *[TimeFormatDirectionCode|#TimeFormatDirectionCode]* _direction_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| timeValueInSeconds | number | The time value in seconds to format. |
| formatType | [TimeFormatStyleCode|#TimeFormatStyleCode] | The style code for formatting. |
| precisionType | [TimeFormatPrecisionCode|#TimeFormatPrecisionCode] | The precision code for formatting. |
| direction | [TimeFormatDirectionCode|#TimeFormatDirectionCode] | The direction code for formatting. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| formattedTimeString | string | The formatted time string. |
| nextUpdateTimeInSec | number | The time in seconds until the next update. |

## Example

```lua
local formattedTime, nextUpdate = FormatTimeSeconds(3600, TIME_FORMAT_STYLE_SHORT, TIME_FORMAT_PRECISION_SECONDS, TIME_FORMAT_DIRECTION_BACKWARDS)
