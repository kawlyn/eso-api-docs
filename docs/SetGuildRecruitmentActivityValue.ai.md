+++
title = "SetGuildRecruitmentActivityValue"
api_version = "101051"
category = "Guilds"
+++

# SetGuildRecruitmentActivityValue

Sets the selected state for a specific recruitment activity for a guild.

## Signature

```lua
SetGuildRecruitmentActivityValue(*integer* _guildId_, *[GuildActivityAttributeValue|#GuildActivityAttributeValue]* _activity_, *bool* _selected_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| activity | [GuildActivityAttributeValue|#GuildActivityAttributeValue] | The specific activity to set the value for. |
| selected | bool | Whether the activity is selected. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGuildRecruitmentActivityValue(guildId, GUILD_ACTIVITY_PVP, true)
