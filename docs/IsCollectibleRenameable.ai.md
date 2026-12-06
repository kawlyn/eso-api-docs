+++
title = "IsCollectibleRenameable"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectibleRenameable

Returns true if the specified collectible can be renamed.

## Signature

```lua
IsCollectibleRenameable(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The collectible ID to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isRenameable | bool | True if the collectible can be renamed, otherwise false. |

## Example

```lua
local canRename = IsCollectibleRenameable(12345)
