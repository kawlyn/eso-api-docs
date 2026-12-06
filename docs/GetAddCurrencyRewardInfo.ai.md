+++
title = "GetAddCurrencyRewardInfo"
api_version = "101051"
category = "General"
+++

# GetAddCurrencyRewardInfo

Returns the currency type associated with a specific reward entry.

## Signature

```lua
GetAddCurrencyRewardInfo(*integer* _rewardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | The type of currency associated with the reward entry. |

## Example

```lua
local currencyType = GetAddCurrencyRewardInfo(rewardId)
