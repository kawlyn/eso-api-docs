+++
title = "SetOrClearCollectibleUserFlag"
api_version = "101051"
category = "Collectibles"
+++

# SetOrClearCollectibleUserFlag

Sets or clears a user-defined flag for a collectible.

## Signature

```lua
SetOrClearCollectibleUserFlag(*integer* _collectibleId_, *[CollectibleUserFlags|#CollectibleUserFlags]* _userFlag_, *bool* _isSet_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |
| userFlag | [CollectibleUserFlags|#CollectibleUserFlags] | The flag to set or clear. |
| isSet | bool | If true, sets the flag. If false, clears the flag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetOrClearCollectibleUserFlag(12345, COLLECTIBLE_USER_FLAG_FAVORITE, true)
