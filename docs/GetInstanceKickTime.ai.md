+++
title = "GetInstanceKickTime"
api_version = "101051"
category = "Group & Instance"
+++

# GetInstanceKickTime

Returns the time remaining before a player is kicked from an instance and the total duration of the kick timer.

## Signature

```lua
GetInstanceKickTime()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| remainingTimeMs | integer:nilable | The time remaining in milliseconds. |
| totalTimeMs | integer:nilable | The total duration of the kick timer in milliseconds. |

## Example

```lua
local timeRemaining, totalTime = GetInstanceKickTime()
