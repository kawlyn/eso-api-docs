+++
title = "GetFormattedTime"
api_version = "101051"
category = "General"
+++

# GetFormattedTime

Returns a formatted time string representing the duration since the event occurred.

## Signature

```lua
GetFormattedTime()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| formattedTime | integer | Returns the duration since the event timestamp as a formatted string. |

## Example

```lua
local formattedTime = eventData:GetFormattedTime()
control.timeLabel:SetText(formattedTime)
