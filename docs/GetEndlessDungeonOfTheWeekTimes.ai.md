+++
title = "GetEndlessDungeonOfTheWeekTimes"
api_version = "101051"
category = "General"
+++

# GetEndlessDungeonOfTheWeekTimes

Returns the time remaining until the current dungeon of the week ends and the time until the next dungeon of the week starts.

## Signature

```lua
GetEndlessDungeonOfTheWeekTimes()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| secondsUntilEnd | integer | Time remaining until the current dungeon of the week ends. |
| secondsUntilNextStart | integer | Time remaining until the next dungeon of the week starts. |

## Example

```lua
local secsUntilEnd, secsUntilNextStart = GetEndlessDungeonOfTheWeekTimes()
