+++
title = "GetGroupFinderSearchListingFirstLockingCollectibleId"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderSearchListingFirstLockingCollectibleId

Returns the collectible ID of the first locking collectible in a Group Finder search listing.

## Signature

```lua
*GetGroupFinderSearchListingFirstLockingCollectibleId(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the Group Finder search listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The collectible ID of the first locking collectible in the listing. |

## Example

```lua
local collectibleId = GetGroupFinderSearchListingFirstLockingCollectibleId(listingIndex)
