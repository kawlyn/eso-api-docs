+++
title = "GetTributeCardUpgradeRewardTributeCardUpgradeInfo"
api_version = "101051"
category = "General"
+++

# GetTributeCardUpgradeRewardTributeCardUpgradeInfo

Retrieves the patron definition ID and card index for a specific tribute card upgrade reward.

## Signature

```lua
GetTributeCardUpgradeRewardTributeCardUpgradeInfo(*integer* _rewardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the tribute card upgrade reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tributePatronDefId | integer | The definition ID of the patron associated with the reward. |
| tributeCardIndex | luaindex | The index of the card associated with the reward. |

## Example

```lua
local patronId, cardIndex = GetTributeCardUpgradeRewardTributeCardUpgradeInfo(rewardId)
