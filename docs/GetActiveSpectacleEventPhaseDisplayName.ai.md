+++
title = "GetActiveSpectacleEventPhaseDisplayName"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventPhaseDisplayName

Returns the display name of the current phase for a given active spectacle event ID.

## Signature

```lua
GetActiveSpectacleEventPhaseDisplayName(*integer* _activeSpectacleEventId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the active spectacle event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the current phase. |

## Example

```lua
local phaseDisplayName = GetActiveSpectacleEventPhaseDisplayName(spectacleId)
local phaseHeader = zo_strformat(SI_SPECTACLE_EVENTS_PHASE_NUMBER_AND_NAME_FORMATTER, currentPhase, phaseDisplayName)
