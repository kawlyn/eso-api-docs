+++
title = "GetBagForCollectible"
api_version = "101051"
category = "Collectibles"
+++

# GetBagForCollectible

Returns the inventory bag ID for a specific collectible.

## Signature

```lua
GetBagForCollectible(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag]:nilable | The bag ID where the collectible is located. |

## Example

```lua
local bagId = GetBagForCollectible(collectibleId)
