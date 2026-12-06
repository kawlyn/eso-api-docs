+++
title = "GetNumGuildInvitees"
api_version = "101051"
category = "Guilds"
+++

# GetNumGuildInvitees

Returns the number of players currently invited to the specified guild.

## Signature

```lua
GetNumGuildInvitees(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numGuildInvitees | integer | The number of invitees. |

## Example

```lua
local numGuildInvitees = GetNumGuildInvitees(guildId)
for guildInviteeIndex = 1, numGuildInvitees do
    local displayName, rankIndex = GetGuildInviteeInfo(guildId, guildInviteeIndex)
end
