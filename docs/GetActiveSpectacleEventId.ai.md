+++
title = "GetActiveSpectacleEventId"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventId

Returns the definition ID of the active spectacle event at the specified index.

## Signature

```lua
GetActiveSpectacleEventId(luaindex activeSpectacleEventIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventIndex | luaindex | The index of the active spectacle event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| spectacleEventDefId | integer | The definition ID of the spectacle event. |

## Example

```lua
local numActiveSpectacleEvents = GetNumActiveSpectacleEvents()

for activeSpectacleEventIndex = 1, numActiveSpectacleEvents do
    local activeSpectacleEventId = GetActiveSpectacleEventId(activeSpectacleEventIndex)
    local currentPhase, numPhases = GetActiveSpectacleEventPhaseInfo(activeSpectacleEventId)
end
