+++
title = "GetMaxTradingHouseFilterExactTerms"
api_version = "101051"
category = "General"
+++

# GetMaxTradingHouseFilterExactTerms

Returns the maximum number of exact terms allowed for a specific trading house filter type.

## Signature

```lua
GetMaxTradingHouseFilterExactTerms(*[TradingHouseFilterType|#TradingHouseFilterType]* _filterType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| filterType | [TradingHouseFilterType|#TradingHouseFilterType] | The type of trading house filter to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxReturns | integer | The maximum number of exact terms allowed for the specified filter type. |

## Example

```lua
local maxExactTerms = GetMaxTradingHouseFilterExactTerms(TRADING_HOUSE_FILTER_TYPE_NAME_HASH)
