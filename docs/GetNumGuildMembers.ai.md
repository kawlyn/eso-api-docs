+++
title = "GetNumGuildMembers"
api_version = "101051"
category = "Guilds"
+++

# GetNumGuildMembers

Returns the total number of members in the specified guild.

## Signature

```lua
GetNumGuildMembers(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numGuildMembers | integer | The total number of members in the specified guild. |

## Example

```lua
local numMembers = GetNumGuildMembers(guildId)
