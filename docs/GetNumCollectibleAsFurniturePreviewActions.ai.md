+++
title = "GetNumCollectibleAsFurniturePreviewActions"
api_version = "101051"
category = "Collectibles"
+++

# GetNumCollectibleAsFurniturePreviewActions

Returns the number of actions available for a specific collectible variation in the furniture preview context.

## Signature

```lua
GetNumCollectibleAsFurniturePreviewActions(*integer* _collectibleDefId_, *luaindex* _variation_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleDefId | integer | The collectible definition ID. |
| variation | luaindex | The variation index of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numActions | integer | The number of actions available for the furniture preview variation. |

## Example

```lua
local collectibleId = 12345
local variationIndex = 1
local numActions = GetNumCollectibleAsFurniturePreviewActions(collectibleId, variationIndex)
