+++
title = "GetCurrentHouseTourListingOwnerDisplayName"
api_version = "101051"
category = "General"
+++

# GetCurrentHouseTourListingOwnerDisplayName

Returns the display name of the owner of the current house tour listing.

## Signature

```lua
GetCurrentHouseTourListingOwnerDisplayName()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ownerDisplayName | string | The display name of the owner of the current house tour listing. |

## Example

```lua
{
    collectibleId = collectibleId,
    houseId = GetCurrentHouseTourListingHouseId(),
    nickname = nickname,
    ownerDisplayName = GetCurrentHouseTourListingOwnerDisplayName(),
    isCurrentHouse = true,
}
