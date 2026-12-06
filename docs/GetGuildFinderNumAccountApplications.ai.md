+++
title = "GetGuildFinderNumAccountApplications"
api_version = "101051"
category = "Guilds"
+++

# GetGuildFinderNumAccountApplications

Returns the number of account applications currently listed in the guild finder.

## Signature

```lua
GetGuildFinderNumAccountApplications()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numApplications | integer | The number of account applications. |

## Example

```lua
local numApps = GetGuildFinderNumAccountApplications()
for i = 1, numApps do
    local guildId, level, championPoints, alliance, classId, guildName, guildAlliance, accountName, characterName, achievementPoints, applicationMessage = GetGuildFinderAccountApplicationInfo(i)
    local timeRemainingS = GetGuildFinderAccountApplicationDuration(i)
end
