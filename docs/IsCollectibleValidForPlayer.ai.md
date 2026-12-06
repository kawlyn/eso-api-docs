+++
title = "IsCollectibleValidForPlayer"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectibleValidForPlayer

Checks if a collectible is valid for the current player.

## Signature

```lua
IsCollectibleValidForPlayer(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isValidForPlayer | bool | True if the collectible is valid for the player, false otherwise. |

## Example

```lua
local isValid = IsCollectibleValidForPlayer(collectibleId)
