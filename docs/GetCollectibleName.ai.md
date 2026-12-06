+++
title = "GetCollectibleName"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleName

Retrieves the localized name of a collectible based on its ID.

## Signature

```lua
GetCollectibleName(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The localized name of the collectible. |

## Example

```lua
local name = GetCollectibleName(collectibleId)
