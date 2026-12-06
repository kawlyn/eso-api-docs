+++
title = "SetTradingHouseFilter"
api_version = "101051"
category = "General"
+++

# SetTradingHouseFilter

Sets a filter for the trading house search based on the specified type and values.

## Signature

```lua
SetTradingHouseFilter([TradingHouseFilterType|#TradingHouseFilterType] filterType, integer:nilable values)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| filterType | [TradingHouseFilterType|#TradingHouseFilterType] | The type of filter to set. |
| values | integer:nilable | The integer value(s) to apply to the filter. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | True if the filter was set successfully, otherwise false. |

## Example

```lua
local success = SetTradingHouseFilter(TRADING_HOUSE_FILTER_TYPE_NAME, 12345)
