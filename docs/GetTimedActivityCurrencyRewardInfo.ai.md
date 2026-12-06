+++
title = "GetTimedActivityCurrencyRewardInfo"
api_version = "101051"
category = "General"
+++

# GetTimedActivityCurrencyRewardInfo

Retrieves the currency type and quantity for a timed activity reward based on the provided index.

## Signature

```lua
GetTimedActivityCurrencyRewardInfo(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the timed activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | CurrencyType | The type of currency awarded. |
| quantity | integer | The amount of currency awarded. |

## Example

```lua
local rewardCurrency, rewardCurrencyAmount = GetTimedActivityCurrencyRewardInfo(index)
