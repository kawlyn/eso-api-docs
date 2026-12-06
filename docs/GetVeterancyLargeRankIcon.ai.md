+++
title = "GetVeterancyLargeRankIcon"
api_version = "101051"
category = "General"
+++

# GetVeterancyLargeRankIcon

Returns the texture name for the large rank icon of a specific rank.

## Signature

```lua
GetVeterancyLargeRankIcon(luaindex rank, integer:nilable seasonId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | luaindex | The rank index. |
| seasonId | integer:nilable | The season ID (optional). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The texture name for the large rank icon. |

## Example

```lua
local icon = GetVeterancyLargeRankIcon(rank, seasonId)
