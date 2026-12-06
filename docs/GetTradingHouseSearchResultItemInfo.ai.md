+++
title = "GetTradingHouseSearchResultItemInfo"
api_version = "101051"
category = "General"
+++

# GetTradingHouseSearchResultItemInfo

Retrieves detailed information about an item found in the Trading House search results at the specified index.

## Signature

```lua
GetTradingHouseSearchResultItemInfo(index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the item in the search results. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The icon of the item. |
| itemName | string | The name of the item. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | The display quality of the item. |
| stackCount | integer | The number of items in the stack. |
| sellerName | string | The name of the seller. |
| timeRemaining | integer | The time remaining for the listing. |
| purchasePrice | integer | The total purchase price. |
| currencyType | [CurrencyType|#CurrencyType] | The type of currency used for the purchase. |
| itemUniqueId | id64 | The unique ID of the item. |
| purchasePricePerUnit | number | The price per unit. |

## Example

```lua
local icon, name, displayQuality, stackCount, sellerName, timeRemaining, purchasePrice, currencyType, itemUniqueId, purchasePricePerUnit = GetTradingHouseSearchResultItemInfo(index)
