+++
title = "GetMarketProductsForItem"
api_version = "101051"
category = "General"
+++

# GetMarketProductsForItem

Returns the market product ID for the specified item, optionally filtering for only active listings.

## Signature

```lua
GetMarketProductsForItem(*integer* _itemId_, *bool* _onlyActiveListings_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemId | integer | The ID of the item to query. |
| onlyActiveListings | bool | If true, returns only active listings. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The market product ID associated with the item. |

## Example

```lua
local itemId = 12345
local products = GetMarketProductsForItem(itemId, false)
