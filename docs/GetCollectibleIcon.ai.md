+++
title = "GetCollectibleIcon"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleIcon

Returns the icon texture name for a specific collectible ID.

## Signature

```lua
GetCollectibleIcon(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The icon texture name for the collectible. |

## Example

```lua
local icon = GetCollectibleIcon(collectibleId)
