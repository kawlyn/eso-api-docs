+++
title = "GetGuildPrimaryFocusAttribute"
api_version = "101051"
category = "Guilds"
+++

# GetGuildPrimaryFocusAttribute

Returns the primary focus attribute of a guild.

## Signature

```lua
GetGuildPrimaryFocusAttribute(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| primaryFocus | GuildFocusAttributeValue | The primary focus attribute of the guild. |

## Example

```lua
local focus = GetGuildPrimaryFocusAttribute(guildId)
