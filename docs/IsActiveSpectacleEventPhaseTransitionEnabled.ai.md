+++
title = "IsActiveSpectacleEventPhaseTransitionEnabled"
api_version = "101051"
category = "General"
+++

# IsActiveSpectacleEventPhaseTransitionEnabled

Checks whether phase transition is enabled for the specified spectacle event.

## Signature

```lua
IsActiveSpectacleEventPhaseTransitionEnabled(*integer* _activeSpectacleEventId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the spectacle event to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| phaseTransitionEnabled | bool | True if phase transition is enabled, false otherwise. |

## Example

```lua
if not IsActiveSpectacleEventPhaseTransitionEnabled(spectacleEventId) then
    -- Handle phase transition disabled
end
