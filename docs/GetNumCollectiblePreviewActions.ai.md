+++
title = "GetNumCollectiblePreviewActions"
api_version = "101051"
category = "Collectibles"
+++

# GetNumCollectiblePreviewActions

Returns the number of actions available for a specific collectible variation.

## Signature

```lua
GetNumCollectiblePreviewActions(*integer* _collectibleDefId_, *luaindex* _variation_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleDefId | integer | The unique identifier of the collectible. |
| variation | luaindex | The index of the collectible variation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numActions | integer | The number of actions available for the collectible variation. |

## Example

```lua
local numActions = GetNumCollectiblePreviewActions(collectibleId, variationIndex)
