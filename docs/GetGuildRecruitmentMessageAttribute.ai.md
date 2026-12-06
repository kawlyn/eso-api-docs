+++
title = "GetGuildRecruitmentMessageAttribute"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRecruitmentMessageAttribute

Retrieves the recruitment message string for a specific guild.

## Signature

```lua
GetGuildRecruitmentMessageAttribute(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| recruitmentMessage | string | The recruitment message string. |

## Example

```lua
local guildData = {}
guildData.guildId = 12345
guildData.recruitmentMessage = GetGuildRecruitmentMessageAttribute(guildData.guildId)
