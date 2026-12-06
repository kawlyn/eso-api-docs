+++
title = "GetTamrielTomePremiumPlusBonusRewardInfo"
api_version = "101051"
category = "General"
+++

# GetTamrielTomePremiumPlusBonusRewardInfo

Retrieves the ID and quantity of the premium plus bonus reward for a specific Tamriel Tome.

## Signature

```lua
GetTamrielTomePremiumPlusBonusRewardInfo(integer tamrielTomeId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tamrielTomeId | integer | The ID of the Tamriel Tome. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the bonus reward. |
| rewardQuantity | integer | The quantity of the bonus reward. |

## Example

```lua
local bonusRewardId, bonusRewardQuantity = GetTamrielTomePremiumPlusBonusRewardInfo(tomeId)
