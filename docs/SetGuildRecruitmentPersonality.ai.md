+++
title = "SetGuildRecruitmentPersonality"
api_version = "101051"
category = "Guilds"
+++

# SetGuildRecruitmentPersonality

Sets the personality attribute value for a specific guild's recruitment profile.

## Signature

```lua
SetGuildRecruitmentPersonality(integer guildId, GuildPersonalityAttributeValue personality)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| personality | GuildPersonalityAttributeValue | The personality attribute value to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGuildRecruitmentPersonality(guildId, GUILD_PERSONALITY_ATTRIBUTE_VALUE_ITERATION_END)
