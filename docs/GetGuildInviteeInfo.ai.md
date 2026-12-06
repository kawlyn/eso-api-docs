+++
title = "GetGuildInviteeInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildInviteeInfo

Retrieves the display name and rank index of a guild invitee.

## Signature

```lua
GetGuildInviteeInfo(*integer* _guildId_, *luaindex* _inviteeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| inviteeIndex | luaindex | The index of the invitee in the list of pending invites. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The display name of the invitee. |
| rankIndex | luaindex | The rank index of the invitee. |

## Example

```lua
local numGuildInvitees = GetNumGuildInvitees(guildId)
for guildInviteeIndex = 1, numGuildInvitees do
    local displayName, rankIndex = GetGuildInviteeInfo(guildId, guildInviteeIndex)
end
