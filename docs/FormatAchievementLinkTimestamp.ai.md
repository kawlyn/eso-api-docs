+++
title = "FormatAchievementLinkTimestamp"
api_version = "101051"
category = "General"
+++

# FormatAchievementLinkTimestamp

Formats a timestamp string into its date and time components.

## Signature

```lua
FormatAchievementLinkTimestamp(*string* _timestamp_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| timestamp | string | The timestamp string to format. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| date | string | The date component of the timestamp. |
| time | string | The time component of the timestamp. |

## Example

```lua
local date, time = FormatAchievementLinkTimestamp("1234567890")
