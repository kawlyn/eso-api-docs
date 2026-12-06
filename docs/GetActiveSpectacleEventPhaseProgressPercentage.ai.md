+++
title = "GetActiveSpectacleEventPhaseProgressPercentage"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventPhaseProgressPercentage

Returns the progress of the current phase for a specific spectacle event as a value between 0.0 and 1.0.

## Signature

```lua
GetActiveSpectacleEventPhaseProgressPercentage(*integer* _activeSpectacleEventId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the active spectacle event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| progressPercentage | number | The progress of the current phase as a value between 0.0 and 1.0. |

## Example

```lua
local progressPercentage = GetActiveSpectacleEventPhaseProgressPercentage(spectacleId)
self.progressStatusBar:SetValue(progressPercentage)
