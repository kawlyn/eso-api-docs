+++
title = "QueryCampaignLeaderboardData"
api_version = "101051"
category = "General"
+++

# QueryCampaignLeaderboardData

Queries campaign leaderboard data for a specified alliance and returns the data ready state.

## Signature

```lua
QueryCampaignLeaderboardData([Alliance|#Alliance] alliance)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| alliance | [Alliance|#Alliance] | The alliance to query the leaderboard for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| readyState | [LeaderboardDataReadyState|#LeaderboardDataReadyState] | The ready state of the queried leaderboard data. |

## Example

```lua
QueryCampaignLeaderboardData(ALLIANCE_NONE)
