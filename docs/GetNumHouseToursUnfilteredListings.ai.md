+++
title = "GetNumHouseToursUnfilteredListings"
api_version = "101051"
category = "General"
+++

# GetNumHouseToursUnfilteredListings

Returns the number of unfiltered house tour listings of a specified type.

## Signature

```lua
GetNumHouseToursUnfilteredListings(*[HouseTourListingType|#HouseTourListingType]* _listingType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| listingType | [HouseTourListingType|#HouseTourListingType] | The type of listing to count. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numUnfilteredListings | integer | The number of unfiltered listings of the specified type. |

## Example

```lua
local numFavoritesUsed = GetNumHouseToursUnfilteredListings(HOUSE_TOURS_LISTING_TYPE_FAVORITE)
