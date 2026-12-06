+++
title = "RequestPostItemOnTradingHouse"
api_version = "101051"
category = "General"
+++

# RequestPostItemOnTradingHouse

Requests to post an item to the trading house.

## Signature

```lua
RequestPostItemOnTradingHouse(*[Bag|#Bag]* _bag_, *integer* _slot_, *integer* _quantity_, *integer* _postingPrice_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bag | [Bag|#Bag] | The bag containing the item. |
| slot | integer | The slot number of the item. |
| quantity | integer | The number of items to post. |
| postingPrice | integer | The price to list the item for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local stackCount = 5
local desiredPrice = 1000
RequestPostItemOnTradingHouse(BAG_BACKPACK, 1, stackCount, desiredPrice)
