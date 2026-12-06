+++
title = "GetCurrentHouseTourListingHouseId"
api_version = "101051"
category = "General"
+++

# GetCurrentHouseTourListingHouseId

Returns the ID of the house currently being toured in a listing.

## Signature

```lua
GetCurrentHouseTourListingHouseId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house currently being toured in the listing. |

## Example

```lua
local listingData =
{
    collectibleId = collectibleId,
    houseId = GetCurrentHouseTourListingHouseId(),
    nickname = nickname,
    ownerDisplayName = GetCurrentHouseTourListingOwnerDisplayName(),
    isCurrentHouse = true,
}
