+++
title = "IsCollectiblePlaceableFurniture"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectiblePlaceableFurniture

Checks whether a collectible is placeable furniture.

## Signature

```lua
IsCollectiblePlaceableFurniture(*integer* _collectibleId_, *bool* _ignoreHideMode_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |
| ignoreHideMode | bool | Whether to ignore the hide mode status. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPlaceable | bool | True if the collectible is placeable furniture, false otherwise. |

## Example

```lua
local isPlaceable = IsCollectiblePlaceableFurniture(collectibleId)
