+++
title = "GetActiveTributeCampaignTierRewardListId"
api_version = "101051"
category = "General"
+++

# GetActiveTributeCampaignTierRewardListId

Returns the reward list ID for a specific tribute campaign tier.

## Signature

```lua
GetActiveTributeCampaignTierRewardListId(*[TributeTier|#TributeTier]* _tributeCampaignRank_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tributeCampaignRank | [TributeTier|#TributeTier] | The rank of the tribute campaign tier. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardListId | integer | The ID of the reward list for the specified tribute campaign tier. |

## Example

```lua
local rankUpRewardListId = GetActiveTributeCampaignTierRewardListId(rank)
local rankUpRewardList = REWARDS_MANAGER:GetAllRewardInfoForRewardList(rankUpRewardListId)
