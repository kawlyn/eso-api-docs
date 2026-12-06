+++
title = "GetChampionPointPoolForRank"
api_version = "101051"
category = "General"
+++

# GetChampionPointPoolForRank

Returns the champion discipline type associated with a specific rank.

## Signature

```lua
GetChampionPointPoolForRank(*integer* _rank_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | integer | The rank to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| disciplineType | ChampionDisciplineType | The discipline type for the specified rank. |

## Example

```lua
local poolType = GetChampionPointPoolForRank(50)
