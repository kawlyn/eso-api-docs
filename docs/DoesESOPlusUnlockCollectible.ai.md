+++
title = "DoesESOPlusUnlockCollectible"
api_version = "101051"
category = "Collectibles"
+++

# DoesESOPlusUnlockCollectible

Checks if a collectible is unlocked via an ESO Plus subscription.

## Signature

```lua
DoesESOPlusUnlockCollectible(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unlockedViaSubscription | bool | True if the collectible is unlocked via subscription, false otherwise. |

## Example

```lua
local isUnlocked = DoesESOPlusUnlockCollectible(12345)
