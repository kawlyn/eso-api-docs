+++
title = "GetTamrielTomesEndOfSeasonAutoClaimInfoForReward"
api_version = "101051"
category = "General"
+++

# GetTamrielTomesEndOfSeasonAutoClaimInfoForReward

Returns boolean values indicating whether a specific reward in the Tamriel Tomes end-of-season track was automatically claimed or fallback auto-claimed.

## Signature

```lua
GetTamrielTomesEndOfSeasonAutoClaimInfoForReward(luaindex tier, [RewardTrackComponent|#RewardTrackComponent] rewardTrackComponent, luaindex rewardIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tier | luaindex | The tier of the reward track. |
| rewardTrackComponent | [RewardTrackComponent|#RewardTrackComponent] | The component of the reward track. |
| rewardIndex | luaindex | The index of the specific reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| wasAutoClaimed | bool | True if the reward was automatically claimed. |
| wasFallbackAutoClaimed | bool | True if the reward was fallback auto-claimed. |

## Example

```lua
local wasAutoClaimed, wasFallbackAutoClaim = GetTamrielTomesEndOfSeasonAutoClaimInfoForReward(rewardTier, rewardComponent, rewardIndex)

if wasAutoClaimed or wasFallbackAutoClaim then
    -- Handle the auto-claimed reward
end
