+++
title = "IsCurrentlyPreviewingFurnitureCollectible"
api_version = "101051"
category = "Collectibles"
+++

# IsCurrentlyPreviewingFurnitureCollectible

Checks whether a specific furniture collectible is currently being previewed in the housing editor.

## Signature

```lua
IsCurrentlyPreviewingFurnitureCollectible(collectibleId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the furniture collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPreviewing | bool | True if the collectible is currently being previewed, false otherwise. |

## Example

```lua
local isPreviewing = IsCurrentlyPreviewingFurnitureCollectible(12345)
