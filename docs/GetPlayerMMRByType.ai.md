+++
title = "GetPlayerMMRByType"
api_version = "101051"
category = "General"
+++

# GetPlayerMMRByType

Returns the player's Matchmaking Rating (MMR) for a specified LFG activity type.

## Signature

```lua
GetPlayerMMRByType([LFGActivity|#LFGActivity] activity)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activity | [LFGActivity|#LFGActivity] | The LFG activity type to query the MMR for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mmrRating | integer | The player's current MMR for the specified activity. |

## Example

```lua
local currentMMR = GetPlayerMMRByType(LFG_ACTIVITY_TYPE_DUNGEON)
