+++
title = "GetTradingHousePostPriceInfo"
api_version = "101051"
category = "General"
+++

# GetTradingHousePostPriceInfo

Calculates the listing fee, trading house cut, and expected profit for a specific item listing price.

## Signature

```lua
GetTradingHousePostPriceInfo(*integer* _desiredPostPrice_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| desiredPostPrice | integer | The price at which the item will be listed. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| listingFee | integer | The fee charged for posting the item. |
| tradingHouseCut | integer | The portion of the sale price retained by the trading house. |
| expectedProfit | integer | The net profit after subtracting the listing fee and trading house cut. |

## Example

```lua
local listingFee, tradingHouseCut, profit = GetTradingHousePostPriceInfo(sellPrice)
