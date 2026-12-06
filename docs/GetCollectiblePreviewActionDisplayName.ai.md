+++
title = "GetCollectiblePreviewActionDisplayName"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectiblePreviewActionDisplayName

Returns the display name of a specific action for a collectible preview.

## Signature

```lua
GetCollectiblePreviewActionDisplayName(*integer* _collectibleDefId_, *luaindex* _variation_, *luaindex* _action_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleDefId | integer | The collectible definition ID. |
| variation | luaindex | The collectible variation index. |
| action | luaindex | The action index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| previewActionDisplayName | string | The display name of the action. |

## Example

```lua
local actionName = GetCollectiblePreviewActionDisplayName(collectibleId, variationIndex, actionIndex)
