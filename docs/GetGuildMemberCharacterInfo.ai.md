+++
title = "GetGuildMemberCharacterInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildMemberCharacterInfo

Retrieves character information for a specific guild member, including name, class, alliance, level, and zone.

## Signature

```lua
GetGuildMemberCharacterInfo(guildId, memberIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| memberIndex | luaindex | The index of the guild member. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasCharacter | bool | True if the member has a character, false otherwise. |
| characterName | string | The name of the character. |
| zoneName | string | The name of the zone. |
| classType | integer | The type of class. |
| alliance | [Alliance|#Alliance] | The alliance of the character. |
| level | integer | The level of the character. |
| championRank | integer | The champion rank of the character. |
| zoneId | integer | The ID of the zone. |
| consoleId | id64 | The console ID of the character. |

## Example

```lua
local hasCharacter, rawCharacterName, zone, class, alliance, level, championPoints = GetGuildMemberCharacterInfo(guildId, guildMemberIndex)
