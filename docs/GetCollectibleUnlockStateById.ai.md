+++
title = "GetCollectibleUnlockStateById"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleUnlockStateById

Returns the unlock state of a collectible given its ID.

## Signature

```lua
GetCollectibleUnlockStateById(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unlockState | [CollectibleUnlockState|#CollectibleUnlockState] | The unlock state of the collectible. |

## Example

```lua
local collectibleId = 12345
local unlockState = GetCollectibleUnlockStateById(collectibleId)
print(unlockState)
