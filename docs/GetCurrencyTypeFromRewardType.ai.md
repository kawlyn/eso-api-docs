+++
title = "GetCurrencyTypeFromRewardType"
api_version = "101051"
category = "General"
+++

# GetCurrencyTypeFromRewardType

Returns the currency type associated with a specific reward type.

## Signature

```lua
GetCurrencyTypeFromRewardType(*[RewardType|#RewardType]* _rewardType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardType | [RewardType|#RewardType] | The reward type to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | The currency type corresponding to the reward type. |

## Example

```lua
local currencyType = GetCurrencyTypeFromRewardType(REWARD_TYPE_GOLD)
