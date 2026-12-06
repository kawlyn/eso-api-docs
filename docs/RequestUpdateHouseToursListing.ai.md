+++
title = "RequestUpdateHouseToursListing"
api_version = "101051"
category = "General"
+++

# RequestUpdateHouseToursListing

Requests an update to the house tours listing for the specified house ID and tags.

## Signature

```lua
RequestUpdateHouseToursListing(*integer* _houseId_, *[HouseTourListingTag|#HouseTourListingTag]* _tag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house to update. |
| tag | [HouseTourListingTag|#HouseTourListingTag] | The tags to apply to the listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RequestUpdateHouseToursListing(houseId, tag)
