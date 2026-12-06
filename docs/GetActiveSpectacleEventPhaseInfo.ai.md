+++
title = "GetActiveSpectacleEventPhaseInfo"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventPhaseInfo

Returns the current phase index and total number of phases for a specific active spectacle event.

## Signature

```lua
GetActiveSpectacleEventPhaseInfo(*integer* _activeSpectacleEventId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the active spectacle event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentPhase | luaindex | The current phase index of the event. |
| numPhases | integer | The total number of phases in the event. |

## Example

```lua
local currentPhase, numPhases = GetActiveSpectacleEventPhaseInfo(spectacleEventId)
if currentPhase >= numPhases then
    -- There can be a phantom phase at the end of the event to allow for a more graceful ending
    if secondsRemainingUntilStart > 0 then
        -- Handle transition
    end
end
