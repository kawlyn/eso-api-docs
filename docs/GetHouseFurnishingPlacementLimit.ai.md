+++
title = "GetHouseFurnishingPlacementLimit"
api_version = "101051"
category = "General"
+++

# GetHouseFurnishingPlacementLimit

Returns the maximum number of furnishing items that can be placed in a specific category for a given house.

## Signature

```lua
GetHouseFurnishingPlacementLimit(*integer* _houseId_, *[HousingFurnishingLimitType|#HousingFurnishingLimitType]* _limitType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house. |
| limitType | [HousingFurnishingLimitType|#HousingFurnishingLimitType] | The type of furnishing limit to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| furnishingPlacementLimit | integer | The maximum number of items allowed for the specified limit type. |

## Example

```lua
local limit = GetHouseFurnishingPlacementLimit(houseId, HOUSING_FURNISHING_LIMIT_TYPE_BOOKS)
