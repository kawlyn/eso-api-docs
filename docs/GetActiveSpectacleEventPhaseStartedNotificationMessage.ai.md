+++
title = "GetActiveSpectacleEventPhaseStartedNotificationMessage"
api_version = "101051"
category = "General"
+++

# GetActiveSpectacleEventPhaseStartedNotificationMessage

Retrieves the notification message string for when a spectacle event phase has started.

## Signature

```lua
GetActiveSpectacleEventPhaseStartedNotificationMessage(*integer* _activeSpectacleEventId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activeSpectacleEventId | integer | The ID of the active spectacle event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| phaseStartedNotificationMessage | string | The notification message string for the phase started event. |

## Example

```lua
notificationMessage = GetActiveSpectacleEventPhaseStartedNotificationMessage(activeSpectacleEventId)
if notificationMessage ~= "" then
    notificationDescriptor = self:GetNotificationDescriptor(SPECTACLE_EVENT_PHASE_CHANGE_TYPES.STARTED, activeSpectacleEventId, currentPhase)
end
