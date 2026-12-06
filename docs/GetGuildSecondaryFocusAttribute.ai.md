+++
title = "GetGuildSecondaryFocusAttribute"
api_version = "101051"
category = "Guilds"
+++

# GetGuildSecondaryFocusAttribute

Retrieves the secondary focus attribute for a specific guild.

## Signature

```lua
GetGuildSecondaryFocusAttribute(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| secondaryFocus | [GuildFocusAttributeValue|#GuildFocusAttributeValue] | The secondary focus attribute value of the guild. |

## Example

```lua
local guildId = 12345
local focus = GetGuildSecondaryFocusAttribute(guildId)
print(focus)
