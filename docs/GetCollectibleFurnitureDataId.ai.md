+++
title = "GetCollectibleFurnitureDataId"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleFurnitureDataId

Returns the furniture data ID associated with a specific collectible ID.

## Signature

```lua
GetCollectibleFurnitureDataId(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureDataId | integer | The furniture data ID associated with the collectible. |

## Example

```lua
local furnitureDataId = GetCollectibleFurnitureDataId(collectibleId)
