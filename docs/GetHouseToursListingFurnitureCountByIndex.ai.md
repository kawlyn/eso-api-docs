+++
title = "GetHouseToursListingFurnitureCountByIndex"
api_version = "101051"
category = "General"
+++

# GetHouseToursListingFurnitureCountByIndex

Returns the number of furniture items for a specific house tour listing item.

## Signature

```lua
GetHouseToursListingFurnitureCountByIndex(*[HouseTourListingType|#HouseTourListingType]* _listingType_, *luaindex* _listingIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| listingType | [HouseTourListingType|#HouseTourListingType] | None |
| listingIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureCount | integer:nilable | None |

## Example

```lua
local count = GetHouseToursListingFurnitureCountByIndex(HOUSE_TOUR_LISTING_TYPE_EXAMPLE, 0)
