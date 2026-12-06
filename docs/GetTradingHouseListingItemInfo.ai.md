+++
title = "GetTradingHouseListingItemInfo"
api_version = "101051"
category = "General"
+++

# GetTradingHouseListingItemInfo

Retrieves detailed information about a specific item listed in the Trading House, including its icon, name, quality, seller, price, and time remaining.

## Signature

```lua
GetTradingHouseListingItemInfo(index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the listing in the current search results. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The icon texture of the item. |
| itemName | string | The name of the item. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | The quality tier of the item. |
| stackCount | integer | The number of items in the stack. |
| sellerName | string | The name of the player selling the item. |
| timeRemaining | integer | The time remaining for the listing to expire. |
| salePrice | integer | The total price of the listing. |
| currencyType | [CurrencyType|#CurrencyType] | The type of currency used for the sale. |
| itemUniqueId | id64 | The unique identifier for the item. |
| salePricePerUnit | number | The price per unit of the item. |

## Example

```lua
local icon, name, displayQuality, stackCount, sellerName, timeRemaining, purchasePrice, currencyType, itemUniqueId, purchasePricePerUnit = GetTradingHouseListingItemInfo(index)
