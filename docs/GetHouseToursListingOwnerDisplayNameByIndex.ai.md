+++
title = "GetHouseToursListingOwnerDisplayNameByIndex"
api_version = "101051"
category = "General"
+++

# GetHouseToursListingOwnerDisplayNameByIndex

Returns the display name of the owner of a house tour listing at a specific index for a given listing type.

## Signature

```lua
GetHouseToursListingOwnerDisplayNameByIndex(*[HouseTourListingType|#HouseTourListingType]* _listingType_, *luaindex* _listingIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| listingType | [HouseTourListingType|#HouseTourListingType] | The type of house tour listing. |
| listingIndex | luaindex | The index of the listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the listing owner. |

## Example

```lua
local ownerName = GetHouseToursListingOwnerDisplayNameByIndex(HOUSE_TOUR_LISTING_TYPE_SEARCH, 1)
