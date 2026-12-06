+++
title = "GetFallbackReward"
api_version = "101051"
category = "General"
+++

# GetFallbackReward

Retrieves the fallback reward ID and quantity for a specified reward ID.

## Signature

```lua
GetFallbackReward(rewardId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| fallbackRewardId | integer | The ID of the fallback reward. |
| fallbackRewardQuantity | integer | The quantity of the fallback reward. |

## Example

```lua
local fallbackRewardId, fallbackRewardQuantity = GetFallbackReward(rewardId)
if fallbackRewardId ~= 0 then
    -- Logic to handle the fallback reward
end
