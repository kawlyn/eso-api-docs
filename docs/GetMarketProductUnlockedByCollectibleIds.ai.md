+++
title = "GetMarketProductUnlockedByCollectibleIds"
api_version = "101051"
category = "Collectibles"
+++

# GetMarketProductUnlockedByCollectibleIds

Returns a list of collectible IDs associated with a specific market product.

## Signature

```lua
GetMarketProductUnlockedByCollectibleIds(*integer* _marketProductId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleIds | integer | A list of collectible IDs associated with the market product. |

## Example

```lua
local collectibleIds = { GetMarketProductUnlockedByCollectibleIds(marketProductId) }
if #collectibleIds > 0 then
    -- logic to handle collectibles
end
