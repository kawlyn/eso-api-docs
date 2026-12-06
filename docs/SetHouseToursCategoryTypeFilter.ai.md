+++
title = "SetHouseToursCategoryTypeFilter"
api_version = "101051"
category = "General"
+++

# SetHouseToursCategoryTypeFilter

Sets a filter for house tours based on the specified category type and returns a boolean indicating success.

## Signature

```lua
SetHouseToursCategoryTypeFilter(*[HouseTourListingType|#HouseTourListingType]* _listingType_, *[HouseCategoryType|#HouseCategoryType]* _houseCategoryType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| listingType | HouseTourListingType | The type of house tour listing to filter. |
| houseCategoryType | HouseCategoryType | The category type of the house to filter by. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | True if the filter was set successfully, false otherwise. |

## Example

```lua
local success = SetHouseToursCategoryTypeFilter(HouseTourListingType.Private, HouseCategoryType.Altmer)
