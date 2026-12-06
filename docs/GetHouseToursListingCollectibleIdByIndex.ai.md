+++
title = "GetHouseToursListingCollectibleIdByIndex"
api_version = "101051"
category = "Collectibles"
+++

# GetHouseToursListingCollectibleIdByIndex

Returns the collectible ID for a specific house tour listing based on the listing type and index.

## Signature

```lua
GetHouseToursListingCollectibleIdByIndex(*[HouseTourListingType|#HouseTourListingType]* _listingType_, *luaindex* _listingIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| listingType | [HouseTourListingType|#HouseTourListingType] | The type of house tour listing. |
| listingIndex | luaindex | The index of the listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The collectible ID associated with the listing. |

## Example

```lua
local collectibleId = GetHouseToursListingCollectibleIdByIndex(HOUSE_TOUR_LISTING_TYPE_EXPLORATION, 1)
