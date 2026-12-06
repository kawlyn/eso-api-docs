+++
title = "GetCrownCrateRewardInfo"
api_version = "101051"
category = "General"
+++

# GetCrownCrateRewardInfo

Retrieves information about a specific reward in a Crown Crate based on the provided index.

## Signature

```lua
GetCrownCrateRewardInfo(luaindex rewardIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardIndex | luaindex | The index of the reward to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardName | string | The name of the reward. |
| rewardTypeText | string | The text describing the type of the reward. |
| cardFaceImage | textureName | The texture name for the card face image. |
| cardFaceFrameAccentImage | textureName | The texture name for the card face frame accent. |
| gemsExchanged | integer | The number of gems exchanged for the reward. |
| isBonus | bool | True if the reward is a bonus item. |
| crownCrateTierId | integer | The ID of the crate tier. |
| stackCount | integer | The number of items in the stack. |

## Example

```lua
local rewardName, rewardTypeText, cardFaceImage, cardFaceFrameAccentImage, gemsExchanged, isBonus, crownCrateTierId, stackCount = GetCrownCrateRewardInfo(rewardIndex)
