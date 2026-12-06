+++
title = "GetGuildFoundedDate"
api_version = "101051"
category = "Guilds"
+++

# GetGuildFoundedDate

Returns the founding date of a guild as a string.

## Signature

```lua
GetGuildFoundedDate(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| foundedDate | string | The founding date of the specified guild. |

## Example

```lua
local foundedDate = GetGuildFoundedDate(guildId)
print(foundedDate)
