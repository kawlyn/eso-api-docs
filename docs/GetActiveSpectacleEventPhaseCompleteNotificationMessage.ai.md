+++
title = "GetActiveSpectacleEventPhaseCompleteNotificationMessage"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventPhaseCompleteNotificationMessage

Retrieves the notification message string for a specific active spectacle event phase completion.

## Signature

```lua
GetActiveSpectacleEventPhaseCompleteNotificationMessage(*integer* _activeSpectacleEventId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the active spectacle event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| phaseCompleteNotificationMessage | string | The notification message string for the phase completion. |

## Example

```lua
local activeSpectacleEventId = 1
local message = GetActiveSpectacleEventPhaseCompleteNotificationMessage(activeSpectacleEventId)
