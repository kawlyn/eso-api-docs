+++
title = "GetVeterancyRankIcon"
api_version = "101051"
category = "General"
+++

# GetVeterancyRankIcon

Returns the texture name for a specific veteranancy rank.

## Signature

```lua
GetVeterancyRankIcon(luaindex rank, integer:nilable seasonId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | luaindex | The index of the veteranancy rank. |
| seasonId | integer:nilable | The season ID for the veteranancy rank. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The texture name for the veteranancy rank. |

## Example

```lua
local rankIndex = 1
local icon = GetVeterancyRankIcon(rankIndex)
