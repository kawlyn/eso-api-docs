+++
title = "IsHouseToursListingFavoriteByIndex"
api_version = "101051"
category = "General"
+++

# IsHouseToursListingFavoriteByIndex

Checks if a specific house tour listing is marked as a favorite.

## Signature

```lua
IsHouseToursListingFavoriteByIndex(*[HouseTourListingType|#HouseTourListingType]* _listingType_, *luaindex* _listingIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| listingType | [HouseTourListingType|#HouseTourListingType] | The type of house tour listing. |
| listingIndex | luaindex | The index of the house tour listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isFavorite | bool | True if the listing is a favorite, false otherwise. |

## Example

```lua
local isFavorite = IsHouseToursListingFavoriteByIndex(HOUSE_TOURS_LISTING_TYPE_SEARCH, 1)
