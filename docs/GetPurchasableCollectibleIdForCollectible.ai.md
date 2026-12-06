+++
title = "GetPurchasableCollectibleIdForCollectible"
api_version = "101051"
category = "Collectibles"
+++

# GetPurchasableCollectibleIdForCollectible

Returns the ID of the collectible that can be purchased, which may be an override collectible, or 0 if the collectible cannot be purchased.

## Signature

```lua
GetPurchasableCollectibleIdForCollectible(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| purchasableCollectibleId | integer | The ID of the purchasable collectible, or 0 if it cannot be purchased. |

## Example

```lua
local purchasableCollectibleId = GetPurchasableCollectibleIdForCollectible(collectibleId)
local relevantCollectible = (purchasableCollectibleId == 0) and collectibleId or purchasableCollectibleId
