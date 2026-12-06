+++
title = "GetRaidOfTheWeekTimes"
api_version = "101051"
category = "General"
+++

# GetRaidOfTheWeekTimes

Returns the number of seconds remaining until the current raid of the week ends and the number of seconds until the next raid of the week starts.

## Signature

```lua
GetRaidOfTheWeekTimes()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| secondsUntilEnd | integer | Seconds remaining until the current raid of the week ends. |
| secondsUntilNextStart | integer | Seconds remaining until the next raid of the week starts. |

## Example

```lua
local secsUntilEnd, secsUntilNextStart = GetRaidOfTheWeekTimes()
if secsUntilEnd > 0 then
    -- Logic to display countdown
end
