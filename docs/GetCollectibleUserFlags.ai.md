+++
title = "GetCollectibleUserFlags"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleUserFlags

Returns user-specific flags for a collectible based on its ID.

## Signature

```lua
GetCollectibleUserFlags(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| userFlags | [CollectibleUserFlags|#CollectibleUserFlags] | Flags indicating user-specific settings for the collectible. |

## Example

```lua
local userFlags = GetCollectibleUserFlags(collectibleId)
if ZO_FlagHelpers.MaskHasFlag(userFlags, COLLECTIBLE_USER_FLAG_FAVORITE) then
    -- Handle favorite flag
end
