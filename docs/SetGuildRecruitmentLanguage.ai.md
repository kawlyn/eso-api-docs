+++
title = "SetGuildRecruitmentLanguage"
api_version = "101051"
category = "Guilds"
+++

# SetGuildRecruitmentLanguage

Sets the recruitment language attribute for a specific guild.

## Signature

```lua
SetGuildRecruitmentLanguage(integer guildId, GuildLanguageAttributeValue language)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| language | GuildLanguageAttributeValue | The language attribute value to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGuildRecruitmentLanguage(12345, GUILD_LANGUAGE_ATTRIBUTE_VALUE_OTHER)
