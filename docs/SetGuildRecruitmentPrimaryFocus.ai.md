+++
title = "SetGuildRecruitmentPrimaryFocus"
api_version = "101051"
category = "Guilds"
+++

# SetGuildRecruitmentPrimaryFocus

Sets the primary focus attribute for a guild recruitment listing.

## Signature

```lua
SetGuildRecruitmentPrimaryFocus(*integer* _guildId_, *[GuildFocusAttributeValue|#GuildFocusAttributeValue]* _primaryFocus_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | None |
| primaryFocus | [GuildFocusAttributeValue|#GuildFocusAttributeValue] | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGuildRecruitmentPrimaryFocus(guildId, primaryFocus)
