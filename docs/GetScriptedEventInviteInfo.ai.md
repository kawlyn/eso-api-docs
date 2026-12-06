+++
title = "GetScriptedEventInviteInfo"
api_version = "101051"
category = "General"
+++

# GetScriptedEventInviteInfo

Retrieves information about a scripted event invite, including validity, names, and time remaining.

## Signature

```lua
GetScriptedEventInviteInfo(*integer* _eventId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| eventId | integer | The ID of the scripted event invite. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isValid | bool | True if the invite is valid. |
| eventName | string | The name of the scripted event. |
| inviterName | string | The name of the player who sent the invite. |
| questName | string | The name of the quest associated with the event. |
| timeRemainingMS | integer | The time remaining for the invite in milliseconds. |

## Example

```lua
local eventId = 12345
local isValid, eventName, inviterName, questName, _ = GetScriptedEventInviteInfo(eventId)
if isValid then
    OnScriptedWorldEventInvite(NO_EVENT_CODE, eventId, eventName, inviterName, questName)
end
