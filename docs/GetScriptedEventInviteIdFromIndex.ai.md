+++
title = "GetScriptedEventInviteIdFromIndex"
api_version = "101051"
category = "General"
+++

# GetScriptedEventInviteIndex

Retrieves the unique identifier for a scripted event invite at a specific index in the player's list of invites.

## Signature

```lua
GetScriptedEventInviteIndex(luaindex eventIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| eventIndex | luaindex | The index of the invite in the player's list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| eventId | integer | The unique identifier for the scripted event. |

## Example

```lua
local scriptedEventInviteCount = GetNumScriptedEventInvites()
for i = 1, scriptedEventInviteCount do
    local eventId = GetScriptedEventInviteIndex(i)
    local isValid, eventName, inviterName, questName, _ = GetScriptedEventInviteInfo(eventId)
    if isValid then
        OnScriptedWorldEventInvite(NO_EVENT_CODE, eventId, eventName, inviterName, questName)
    end
end
