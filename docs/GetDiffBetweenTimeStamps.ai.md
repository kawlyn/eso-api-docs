+++
title = "GetDiffBetweenTimeStamps"
api_version = "101051"
category = "General"
+++

# GetDiffBetweenTimeStamps

Calculates the difference between two timestamps.

## Signature

```lua
GetDiffBetweenTimeStamps(*integer53* _laterTime_, *integer53* _earlierTime_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| laterTime | integer53 | The later timestamp. |
| earlierTime | integer53 | The earlier timestamp. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| difference | number | The difference between the timestamps. |

## Example

```lua
local currentTimeStamp = GetTimeStamp()
local difference = GetDiffBetweenTimeStamps(currentTimeStamp, timestamp)
