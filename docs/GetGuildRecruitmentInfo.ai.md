+++
title = "GetGuildRecruitmentInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRecruitmentInfo

Retrieves information about a guild's recruitment settings, including status, focus areas, personality, language, and minimum CP requirement.

## Signature

```lua
GetGuildRecruitmentInfo(integer guildId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| recruitmentMessage | string | The recruitment message text. |
| headerMessage | string | The header message text. |
| recruitmentStatus | [GuildRecruitmentStatusAttributeValue|#GuildRecruitmentStatusAttributeValue] | The current recruitment status of the guild. |
| primaryFocus | [GuildFocusAttributeValue|#GuildFocusAttributeValue] | The primary focus attribute of the guild. |
| secondaryFocus | [GuildFocusAttributeValue|#GuildFocusAttributeValue] | The secondary focus attribute of the guild. |
| personality | [GuildPersonalityAttributeValue|#GuildPersonalityAttributeValue] | The personality attribute of the guild. |
| language | [GuildLanguageAttributeValue|#GuildLanguageAttributeValue] | The language attribute of the guild. |
| minimumCP | integer | The minimum Champion Point requirement for the guild. |

## Example

```lua
local recruitmentMessage, headerMessage, recruitmentStatus, primaryFocus, secondaryFocus, personality, language, minimumCP = GetGuildRecruitmentInfo(guildId)
