+++
title = "GetActiveMarketProductListingsForHouseTemplate"
api_version = "101051"
category = "General"
+++

# GetActiveMarketProductListingsForHouseTemplate

Retrieves the market product ID and presentation index for active listings of a specific house template.

## Signature

```lua
GetActiveMarketProductListingsForHouseTemplate(*integer* _houseTemplateId_, *[MarketDisplayGroup|#MarketDisplayGroup]* _displayGroup_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseTemplateId | integer | The ID of the house template. |
| displayGroup | [MarketDisplayGroup|#MarketDisplayGroup] | The market display group to filter by. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product. |
| presentationIndex | luaindex | The presentation index of the listing. |

## Example

```lua
local listings = { GetActiveMarketProductListingsForHouseTemplate(12345, MARKET_DISPLAY_GROUP_DEFAULT) }
