+++
title = "GetLFGSearchTimes"
api_version = "101051"
category = "General"
+++

# GetLFGSearchTimes

Returns the start time and estimated completion time for the current LFG search queue.

## Signature

```lua
GetLFGSearchTimes()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| startTimeMs | integer | The time in milliseconds when the search started. |
| estimatedCompletionTimeMs | integer | The estimated time in milliseconds when the search will complete. |

## Example

```lua
local searchStartTimeMs, searchEstimatedCompletionTimeMs = GetLFGSearchTimes()
local timeSinceSearchStartMs = GetFrameTimeMilliseconds() - searchStartTimeMs
