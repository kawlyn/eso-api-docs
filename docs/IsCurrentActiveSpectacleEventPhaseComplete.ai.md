+++
title = "IsCurrentActiveSpectacleEventPhaseComplete"
api_version = "101051"
category = "General"
+++

# IsCurrentActiveSpectacleEventPhaseComplete

Checks if the current phase of a specific active spectacle event is complete.

## Signature

```lua
IsCurrentActiveSpectacleEventPhaseComplete(activeSpectacleEventId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the active spectacle event to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCurrentPhaseComplete | bool | True if the current phase is complete, false otherwise. |

## Example

```lua
if IsCurrentActiveSpectacleEventPhaseComplete(spectacleId) then
    -- Phase Complete
    local bodySection = tooltip:AcquireSection(tooltip:GetStyle("bodySection"))
    local phaseCompleteString = zo_strformat(SI_SPECTACLE_EVENTS_PHASE_COMPLETE_FORMATTER, currentPhase)
    bodySection:AddLine(phaseCompleteString, tooltip:GetStyle("bodyDescription"), tooltip:GetStyle("whiteFontColor"))
end
