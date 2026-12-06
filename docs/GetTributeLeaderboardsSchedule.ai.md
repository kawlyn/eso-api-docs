+++
title = "GetTributeLeaderboardsSchedule"
api_version = "101051"
category = "General"
+++

# GetTributeLeaderboardsSchedule

Returns the time remaining until the Tribute Leaderboards end and the time until the next cycle starts.

## Signature

```lua
GetTributeLeaderboardsSchedule()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| secondsUntilEnd | integer | Time remaining until the Tribute Leaderboards end. |
| secondsUntilNextStart | integer | Time remaining until the next Tribute Leaderboards cycle starts. |

## Example

```lua
local secondsUntilEnd, secondsUntilNextStart = GetTributeLeaderboardsSchedule()
if secondsUntilEnd > 0 then
    -- Leaderboards are currently active
end
