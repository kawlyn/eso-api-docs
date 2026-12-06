+++
title = "SetHouseToursTagFilter"
api_version = "101051"
category = "General"
+++

# SetHouseToursTagFilter

Sets a tag filter for house tour listings.

## Signature

```lua
SetHouseToursTagFilter(*[HouseTourListingType|#HouseTourListingType]* _listingType_, *[HouseTourListingTag|#HouseTourListingTag]* _tag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| listingType | HouseTourListingType | The type of house tour listing. |
| tag | HouseTourListingTag | The tag to filter the listings by. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | True if the filter was set successfully, otherwise false. |

## Example

```lua
local success = SetHouseToursTagFilter(HouseTourListingType.All, HouseTourListingTag.Ancient)
