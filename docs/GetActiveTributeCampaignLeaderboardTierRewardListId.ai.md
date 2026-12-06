+++
title = "GetActiveTributeCampaignLeaderboardTierRewardListId"
api_version = "101051"
category = "General"
+++

# GetActiveTributeCampaignLeaderboardTierRewardListId

Returns the reward list ID for a specific leaderboard tier in the active tribute campaign.

## Signature

```lua
GetActiveTributeCampaignLeaderboardTierRewardListId(*[TributeLeaderboardTier|#TributeLeaderboardTier]* _tributeCampaignRank_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tributeCampaignRank | [TributeLeaderboardTier|#TributeLeaderboardTier] | The tier identifier. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardListId | integer | The ID of the reward list. |

## Example

```lua
local rewardListId = GetActiveTributeCampaignLeaderboardTierRewardListId(tributeCampaignRank)
