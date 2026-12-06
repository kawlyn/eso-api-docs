+++
title = "ShouldUseFallbackReward"
api_version = "101051"
category = "General"
+++

# ShouldUseFallbackReward

Determines whether a specific reward ID should use a fallback reward instead of the standard reward.

## Signature

```lua
ShouldUseFallbackReward(rewardId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| shouldUseFallback | bool | True if the fallback reward should be used, false otherwise. |

## Example

```lua
local rewardId = 12345
if ShouldUseFallbackReward(rewardId) then
    rewardId = GetFallbackReward(rewardId)
end
