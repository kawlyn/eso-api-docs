+++
title = "GetCollectibleFurnishingLimitType"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleFurnishingLimitType

Returns the furnishing limit type for a specific collectible.

## Signature

```lua
GetCollectibleFurnishingLimitType(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| furnishingLimitType | [HousingFurnishingLimitType|#HousingFurnishingLimitType] | The limit type for the collectible. |

## Example

```lua
local furnishingLimitType = GetCollectibleFurnishingLimitType(collectibleId)
