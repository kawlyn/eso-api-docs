+++
title = "GetSpecializedCollectibleType"
api_version = "101051"
category = "Collectibles"
+++

# GetSpecializedCollectibleType

Returns the specialized type of a collectible based on its ID.

## Signature

```lua
GetSpecializedCollectibleType(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| specializedType | SpecializedCollectibleType | The specialized type of the collectible. |

## Example

```lua
local specializedCollectibleType = GetSpecializedCollectibleType(collectibleId)
