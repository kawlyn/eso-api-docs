+++
title = "GetGuildInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildInfo

Retrieves information about a specific guild, including member counts, online status, leader name, and pending invites.

## Signature

```lua
GetGuildInfo(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numMembers | integer | The total number of members in the guild. |
| numOnline | integer | The number of members currently online. |
| leaderName | string | The name of the guild leader. |
| numInvitees | integer | The number of pending invitees. |

## Example

```lua
local numMembers, _, _, numInvitees = GetGuildInfo(guildId)
