+++
title = "GetGiftMarketProductId"
api_version = "101051"
category = "General"
+++

# GetGiftMarketProductId

Returns the market product ID associated with the specified gift ID.

## Signature

```lua
GetGiftMarketProductId(*id64* _giftId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| giftId | id64 | The ID of the gift. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product associated with the gift. |

## Example

```lua
local marketProductId = GetGiftMarketProductId(data.giftId)
local name, description, icon = GetMarketProductInfo(marketProductId)
