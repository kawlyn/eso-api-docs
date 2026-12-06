+++
title = "RequestUpdateHouseToursListingFavoriteStatusByIndex"
api_version = "101051"
category = "General"
+++

# RequestUpdateHouseToursListingFavoriteStatusByIndex

Requests the server to update the favorite status of a specific house tour listing based on the provided operation type.

## Signature

```lua
RequestUpdateHouseToursListingFavoriteStatusByIndex(*[HouseTourListingType|#HouseTourListingType]* _listingType_, *luaindex* _listingIndex_, *[HouseTourFavoriteOperationType|#HouseTourFavoriteOperationType]* _operationType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| listingType | [HouseTourListingType|#HouseTourListingType] | The type of house tour listing. |
| listingIndex | luaindex | The index of the listing. |
| operationType | [HouseTourFavoriteOperationType|#HouseTourFavoriteOperationType] | The operation to perform on the favorite status. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RequestUpdateHouseToursListingFavoriteStatusByIndex(HOUSE_TOURS_LISTING_TYPE_SEARCH, 1, HOUSE_TOURS_FAVORITE_OPERATION_TYPE_CREATE)
RequestUpdateHouseToursListingFavoriteStatusByIndex(HOUSE_TOURS_LISTING_TYPE_SEARCH, 1, HOUSE_TOURS_FAVORITE_OPERATION_TYPE_DELETE)
