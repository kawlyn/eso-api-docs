+++
title = "GetGuildRecruitmentStatusAttribute"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRecruitmentStatusAttribute

Retrieves the recruitment status attribute value for a specific guild to determine if it is listed for recruitment.

## Signature

```lua
GetGuildRecruitmentStatusAttribute(integer guildId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| recruitmentStatus | GuildRecruitmentStatusAttributeValue | The recruitment status attribute value of the guild. |

## Example

```lua
local guildId = 12345
local isListed = GetGuildRecruitmentStatusAttribute(guildId) == GUILD_RECRUITMENT_STATUS_ATTRIBUTE_VALUE_LISTED
if isListed then
    -- Logic to display recruitment information
end
