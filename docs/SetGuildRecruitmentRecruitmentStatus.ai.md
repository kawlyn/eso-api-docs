+++
title = "SetGuildRecruitmentRecruitmentStatus"
api_version = "101051"
category = "Guilds"
+++

# SetGuildRecruitmentRecruitmentStatus

Sets the recruitment status attribute for a specific guild.

## Signature

```lua
SetGuildRecruitmentRecruitmentStatus(*integer* _guildId_, *[GuildRecruitmentStatusAttributeValue|#GuildRecruitmentStatusAttributeValue]* _recruitmentStatus_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| recruitmentStatus | [GuildRecruitmentStatusAttributeValue|#GuildRecruitmentStatusAttributeValue] | The new recruitment status attribute value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGuildRecruitmentRecruitmentStatus(12345, GUILD_RECRUITMENT_STATUS_ATTRIBUTE_VALUE_ACTIVE)
