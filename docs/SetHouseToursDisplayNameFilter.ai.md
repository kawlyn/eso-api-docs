+++
title = "SetHouseToursDisplayNameFilter"
api_version = "101051"
category = "General"
+++

# SetHouseToursDisplayNameFilter

Sets a filter for the display name of the owner in house tours and returns a boolean indicating success.

## Signature

```lua
SetHouseToursDisplayNameFilter([HouseTourListingType|#HouseTourListingType] listingType, string ownerDisplayName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| listingType | [HouseTourListingType|#HouseTourListingType] | The type of house tour listing to filter. |
| ownerDisplayName | string | The display name of the owner to filter by. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | True if the filter was set successfully, otherwise false. |

## Example

```lua
local success = SetHouseToursDisplayNameFilter(HOUSE_TOUR_LISTING_TYPE_PUBLIC, "PlayerName")
