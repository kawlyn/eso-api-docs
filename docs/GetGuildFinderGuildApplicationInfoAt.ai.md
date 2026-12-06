+++
title = "GetGuildFinderGuildApplicationInfoAt"
api_version = "101051"
category = "Guilds"
+++

# GetGuildFinderGuildApplicationInfoAt

Retrieves detailed information about a specific guild application for a guild ID.

## Signature

```lua
GetGuildFinderGuildApplicationInfoAt(integer guildId, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| index | luaindex | The index of the application. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level of the character. |
| championPoints | integer | The champion points of the character. |
| alliance | [Alliance] | The alliance of the character. |
| classId | integer | The class ID of the character. |
| accountName | string | The account name of the character. |
| characterName | string | The character name. |
| achievementPoints | integer | The achievement points of the character. |
| applicationMessage | string | The message sent with the application. |

## Example

```lua
local level, championPoints, alliance, classId, accountName, characterName, achievementPoints, applicationMessage = GetGuildFinderGuildApplicationInfoAt(guildId, 1)
