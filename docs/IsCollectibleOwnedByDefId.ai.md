+++
title = "IsCollectibleOwnedByDefId"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectibleOwnedByDefId

Checks whether a collectible is owned by its definition ID.

## Signature

```lua
IsCollectibleOwnedByDefId(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The definition ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| owned | bool | True if the collectible is owned, otherwise false. |

## Example

```lua
local ownsCollectible = IsCollectibleOwnedByDefId(collectibleId)
