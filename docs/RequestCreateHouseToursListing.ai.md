+++
title = "RequestCreateHouseToursListing"
api_version = "101051"
category = "General"
+++

# RequestCreateHouseToursListing

This function requests the creation of a house tours listing for a specific house ID and tag.

## Signature

```lua
RequestCreateHouseToursListing(*integer* _houseId_, *[HouseTourListingTag|#HouseTourListingTag]* _tag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house. |
| tag | [HouseTourListingTag|#HouseTourListingTag] | The tag associated with the listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local houseId = 12345
local tags = { "tag1", "tag2" }
RequestCreateHouseToursListing(houseId, unpack(tags))
