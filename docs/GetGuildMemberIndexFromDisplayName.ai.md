+++
title = "GetGuildMemberIndexFromDisplayName"
api_version = "101051"
category = "Guilds"
+++

# GetGuildMemberIndexFromDisplayName

Returns the index of a guild member based on their display name and the guild ID.

## Signature

```lua
GetGuildMemberIndexFromDisplayName(*integer* _guildId_, *string* _displayName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| displayName | string | The display name of the guild member. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| memberIndex | luaindex:nilable | The index of the guild member, or nil if the member is not found. |

## Example

```lua
local guildId = data.channel.guildId
local displayName = "PlayerName"
local memberIndex = GetGuildMemberIndexFromDisplayName(guildId, displayName)
if memberIndex then
    alliance = select(5, GetGuildMemberCharacterInfo(guildId, memberIndex))
end
