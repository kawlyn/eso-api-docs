+++
title = "IsHouseToursListingListedByIndex"
api_version = "101051"
category = "General"
+++

# IsHouseToursListingListedByIndex

Checks if a specific house tour listing is currently listed based on its type and index.

## Signature

```lua
IsHouseToursListingListedByIndex(*[HouseTourListingType|#HouseTourListingType]* _listingType_, *luaindex* _listingIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| listingType | [HouseTourListingType|#HouseTourListingType] | The type of house tour listing to check. |
| listingIndex | luaindex | The index of the house tour listing to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isListed | bool | True if the listing is currently listed, false otherwise. |

## Example

```lua
local isListed = IsHouseToursListingListedByIndex(HouseTourListingType.Private, 1)
