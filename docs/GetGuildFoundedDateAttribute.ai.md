+++
title = "GetGuildFoundedDateAttribute"
api_version = "101051"
category = "Guilds"
+++

# GetGuildFoundedDateAttribute

Retrieves the date a guild was founded as a string.

## Signature

```lua
GetGuildFoundedDateAttribute(integer guildId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| foundedDate | string | The date the guild was founded. |

## Example

```lua
guildData.foundedDateText = GetGuildFoundedDateAttribute(guildData.guildId)
