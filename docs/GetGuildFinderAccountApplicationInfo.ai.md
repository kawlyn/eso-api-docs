+++
title = "GetGuildFinderAccountApplicationInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildFinderAccountApplicationInfo

Retrieves detailed information about a specific account application to a guild found in the Guild Finder.

## Signature

```lua
GetGuildFinderAccountApplicationInfo(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the account application. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The unique identifier of the guild. |
| level | integer | The level of the account. |
| championPoints | integer | The total champion points of the account. |
| alliance | [Alliance|#Alliance] | The alliance of the account. |
| classId | integer | The unique identifier of the character class. |
| guildName | string | The name of the guild. |
| guildAlliance | [Alliance|#Alliance] | The alliance of the guild. |
| accountName | string | The name of the account. |
| characterName | string | The name of the character. |
| achievementPoints | integer | The total achievement points of the account. |
| applicationMessage | string | The message sent by the applicant. |

## Example

```lua
local numApps = GetGuildFinderNumAccountApplications()
for i = 1, numApps do
    local guildId, level, championPoints, alliance, classId, guildName, guildAlliance, accountName, characterName, achievementPoints, applicationMessage = GetGuildFinderAccountApplicationInfo(i)
    -- Process application data
end
