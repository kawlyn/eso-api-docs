+++
title = "GetScriptedEventInviteTimeRemainingMS"
api_version = "101051"
category = "General"
+++

# GetScriptedEventInviteTimeRemainingMS

Returns the time remaining in milliseconds for a scripted event invite.

## Signature

```lua
GetScriptedEventInviteTimeRemainingMS(*integer* _eventId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| eventId | integer | The ID of the scripted event invite. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeRemainingMS | integer | The time remaining in milliseconds. |

## Example

```lua
local timeRemainingMS = GetScriptedEventInviteTimeRemainingMS(eventId)
data.expiresAtS = GetFrameTimeSeconds() + (timeRemainingMS / ZO_ONE_SECOND_IN_MILLISECONDS)
