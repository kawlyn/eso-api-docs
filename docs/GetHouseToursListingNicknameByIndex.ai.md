+++
title = "GetHouseToursListingNicknameByIndex"
api_version = "101051"
category = "General"
+++

# GetHouseToursListingNicknameByIndex

Retrieves the nickname for a house tour listing based on the listing type and index.

## Signature

```lua
GetHouseToursListingNicknameByIndex(*[HouseTourListingType|#HouseTourListingType]* _listingType_, *luaindex* _listingIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| listingType | [HouseTourListingType|#HouseTourListingType] | The type of house tour listing. |
| listingIndex | luaindex | The index of the house tour listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nickname | string | The nickname of the house tour listing. |

## Example

```lua
local nickname = GetHouseToursListingNicknameByIndex(HouseTourListingType.Private, 1)
