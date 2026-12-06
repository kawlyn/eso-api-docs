+++
title = "GetNumHouseToursSearchListings"
api_version = "101051"
category = "General"
+++

# GetNumHouseToursSearchListings

Returns the number of house tour listings found for the specified listing type.

## Signature

```lua
GetNumHouseToursSearchListings(*[HouseTourListingType|#HouseTourListingType]* _listingType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| listingType | [HouseTourListingType|#HouseTourListingType] | The type of house tour listing to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSearchListings | integer | The number of house tour listings found. |

## Example

```lua
local listingType = HOUSE_TOUR_LISTING_TYPE_HOUSE
local numListings = GetNumHouseToursSearchListings(listingType)
for listingIndex = 1, numListings do
    local listingData = ZO_HouseToursListingSearchData:New(listingType, listingIndex)
end
