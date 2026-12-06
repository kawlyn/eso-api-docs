+++
title = "GetTributeQueueLeaverPenaltyMs"
api_version = "101051"
category = "General"
+++

# GetTributeQueueLeaverPenaltyMs

Returns the time penalty in milliseconds for leaving a Tribute queue.

## Signature

```lua
GetTributeQueueLeaverPenaltyMs()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| queueLeaverPenaltyMs | integer | The time penalty in milliseconds for leaving a Tribute queue. |

## Example

```lua
local penaltyMs = GetTributeQueueLeaverPenaltyMs()
local formattedTimeText = ZO_FormatTimeMilliseconds(penaltyMs, TIME_FORMAT_STYLE_COLONS, TIME_FORMAT_PRECISION_TWELVE_HOUR)
