+++
title = "GetCollectibleForBag"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleForBag

Returns the collectible ID associated with the specified bag ID.

## Signature

```lua
GetCollectibleForBag(*[Bag|#Bag]* _bagId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The ID of the bag to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible associated with the bag. |

## Example

```lua
local collectibleId = GetCollectibleForBag(bankingBag)
