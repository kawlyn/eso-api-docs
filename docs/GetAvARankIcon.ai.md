+++
title = "GetAvARankIcon"
api_version = "101051"
category = "General"
+++

# GetAvARankIcon

Returns the texture file path for the Alliance vs. Alliance (AvA) rank icon corresponding to the provided rank.

## Signature

```lua
GetAvARankIcon(*integer* _rank_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | integer | The AvA rank to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rankIcon | textureName | The texture file path for the rank icon. |

## Example

```lua
local size = 64
local rank = 1
local rankIcon = GetAvARankIcon(rank)
local markup = string.format("|t%d:%d:%s:inheritColor|t", size, size, rankIcon)
