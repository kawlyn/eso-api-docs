+++
title = "GetHouseToursListingTagsByIndex"
api_version = "101051"
category = "General"
+++

# GetHouseToursListingTagsByIndex

Retrieves a specific tag for a house tour listing based on the listing type and index.

## Signature

```lua
GetHouseToursListingTagsByIndex(*[HouseTourListingType|#HouseTourListingType]* _listingType_, *luaindex* _listingIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| listingType | [HouseTourListingType|#HouseTourListingType] | The type of house tour listing. |
| listingIndex | luaindex | The index of the house tour listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tag | [HouseTourListingTag|#HouseTourListingTag] | The tag associated with the house tour listing. |

## Example

```lua
local tag = GetHouseToursListingTagsByIndex(HouseTourListingType.Exterior, 1)
