+++
title = "GetCollectibleIdForHouse"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleIdForHouse

Returns the collectible ID associated with the specified house ID.

## Signature

```lua
GetCollectibleIdForHouse(*integer* _houseId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The collectible ID for the house. |

## Example

```lua
local houseId = GetMarketProductHouseId(productId)
if houseId > 0 then
    local houseCollectibleId = GetCollectibleIdForHouse(houseId)
    local houseDisplayName = GetCollectibleName(houseCollectibleId)
end
