+++
title = "CanAcquireCollectibleByDefId"
api_version = "101051"
category = "Collectibles"
+++

# CanAcquireCollectibleByDefId

Determines if a collectible can be acquired based on its definition ID.

## Signature

```lua
CanAcquireCollectibleByDefId(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The definition ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canAcquire | bool | `true` if the collectible can be acquired, `false` otherwise. |

## Example

```lua
local collectibleId = 12345
if CanAcquireCollectibleByDefId(collectibleId) then
    -- Logic to acquire the collectible
end
