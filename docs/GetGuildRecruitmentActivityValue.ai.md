+++
title = "GetGuildRecruitmentActivityValue"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRecruitmentActivityValue

Retrieves the selected state of a specific recruitment activity attribute for a guild.

## Signature

```lua
GetGuildRecruitmentActivityValue(*integer* _guildId_, *[GuildActivityAttributeValue|#GuildActivityAttributeValue]* _activity_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| activity | [GuildActivityAttributeValue|#GuildActivityAttributeValue] | The recruitment activity attribute to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| selected | bool | True if the activity is selected, otherwise false. |

## Example

```lua
local isChecked = GetGuildRecruitmentActivityValue(12345, GUILD_ACTIVITY_ATTRIBUTE_VALUE_PVP)
