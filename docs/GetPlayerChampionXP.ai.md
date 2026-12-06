+++
title = "GetPlayerChampionXP"
api_version = "101051"
category = "General"
+++

# GetPlayerChampionXP

Returns the current champion experience points of the player.

## Signature

```lua
GetPlayerChampionXP()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| championExp | integer | The current champion experience points of the player. |

## Example

```lua
local currentLevel = GetPlayerChampionPointsEarned()
local currentXP = GetPlayerChampionXP()
local totalXP = GetNumChampionXPInChampionPoint(currentLevel)
