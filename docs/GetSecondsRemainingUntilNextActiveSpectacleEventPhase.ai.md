+++
title = "GetSecondsRemainingUntilNextActiveSpectacleEventPhase"
api_version = "101051"
category = "General"
+++

# GetSecondsRemainingUntilNextActiveSpectacleEventPhase

Returns the number of seconds remaining until the next phase of the specified active spectacle event.

## Signature

```lua
GetSecondsRemainingUntilNextActiveSpectacleEventPhase(*integer* _activeSpectacleEventId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the active spectacle event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| secondsRemaining | number | The number of seconds remaining until the next phase begins. |

## Example

```lua
local secondsRemainingUntilStart = GetSecondsRemainingUntilNextActiveSpectacleEventPhase(spectacleEventId)
if secondsRemainingUntilStart < ZO_ONE_MINUTE_IN_SECONDS then
    -- Handle short time remaining
end
