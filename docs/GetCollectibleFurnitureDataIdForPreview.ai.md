+++
title = "GetCollectibleFurnitureDataIdForPreview"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleFurnitureDataIdForPreview

Returns the furniture data ID for a specific collectible used for previewing.

## Signature

```lua
GetCollectibleFurnitureDataIdForPreview(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureDataId | integer | The furniture data ID for the collectible, or 0 if none exists. |

## Example

```lua
local collectibleId = GetCollectibleIdFromLink(itemLink)
if collectibleId and collectibleId > 0 then
    local furnitureDataId = GetCollectibleFurnitureDataIdForPreview(collectibleId)
    if furnitureDataId > 0 then
        -- Handle valid furniture data
    end
end
