+++
title = "GetTamrielTomeFeaturedRewardInfo"
api_version = "101051"
category = "General"
+++

# GetTamrielTomeFeaturedRewardInfo

Retrieves information about a specific featured reward for a Tamriel Tome, including its tier, track component, and index.

## Signature

```lua
GetTamrielTomeFeaturedRewardInfo(integer tamrielTomeId, luaindex featuredRewardIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tamrielTomeId | integer | The ID of the Tamriel Tome. |
| featuredRewardIndex | luaindex | The index of the featured reward to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tier | luaindex | The tier index of the reward. |
| rewardTrackComponent | [RewardTrackComponent] | The component of the reward track. |
| rewardIndex | luaindex | The index of the reward within the tier. |

## Example

```lua
local tomeId = 12345
local numRewards = 3

for i = 1, numRewards do
    local tier, component, index = GetTamrielTomeFeaturedRewardInfo(tomeId, i)
    print("Tier:", tier, "Component:", component, "Index:", index)
end
