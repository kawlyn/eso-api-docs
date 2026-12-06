+++
title = "IsCollectibleUnlocked"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectibleUnlocked

Checks whether the specified collectible is unlocked.

## Signature

```lua
IsCollectibleUnlocked(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUnlocked | bool | True if the collectible is unlocked, false otherwise. |

## Example

```lua
local collectibleId = 12345
if IsCollectibleUnlocked(collectibleId) then
    print("Collectible is unlocked.")
else
    print("Collectible is locked.")
end
