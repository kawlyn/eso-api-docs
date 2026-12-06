+++
title = "SetTradingHouseFilterRange"
api_version = "101051"
category = "General"
+++

# SetTradingHouseFilterRange

Sets a range filter for the trading house search.

## Signature

```lua
SetTradingHouseFilterRange([TradingHouseFilterType|#TradingHouseFilterType] filterType, integer:nilable minValue, integer:nilable maxValue)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| filterType | [TradingHouseFilterType|#TradingHouseFilterType] | The type of filter to set. |
| minValue | integer:nilable | The minimum value for the filter. |
| maxValue | integer:nilable | The maximum value for the filter. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | True if the filter range was set successfully. |

## Example

```lua
SetTradingHouseFilterRange(TRADING_HOUSE_FILTER_TYPE_PRICE, 100, 500)
