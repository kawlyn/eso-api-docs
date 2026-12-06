+++
title = "GetGuildRecruitmentStatus"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRecruitmentStatus

Returns the recruitment status of a specific guild.

## Signature

```lua
GetGuildRecruitmentStatus(integer guildId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| recruitmentStatus | [GuildRecruitmentStatusAttributeValue|#GuildRecruitmentStatusAttributeValue] | The recruitment status of the specified guild. |

## Example

```lua
if GetGuildRecruitmentStatus(guildId) == GUILD_RECRUITMENT_STATUS_ATTRIBUTE_VALUE_LISTED then
    -- Logic to handle listed status
end
