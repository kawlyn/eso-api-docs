+++
title = "SetHouseToursHouseIdFilter"
api_version = "101051"
category = "General"
+++

# SetHouseToursHouseIdFilter

Sets a filter for house IDs based on the specified listing type and returns whether the operation was successful.

## Signature

```lua
SetHouseToursHouseIdFilter(*[HouseTourListingType|#HouseTourListingType]* _listingType_, *integer* _houseId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| listingType | [HouseTourListingType|#HouseTourListingType] | The type of house tour listing to filter. |
| houseId | integer | The ID of the house to filter by. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | True if the filter was set successfully, otherwise false. |

## Example

```lua
local success = SetHouseToursHouseIdFilter(HouseTourListingType.Private, 12345)
