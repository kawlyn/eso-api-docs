+++
title = "SetCustomerServiceTicketHouseListingTarget"
api_version = "101051"
category = "General"
+++

# SetCustomerServiceTicketHouseListingTarget

Sets the target house listing for a customer service ticket submission.

## Signature

```lua
SetCustomerServiceTicketHouseListingTarget(*[HouseTourListingType|#HouseTourListingType]* _listingType_, *luaindex* _listingIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| listingType | [HouseTourListingType|#HouseTourListingType] | The type of house listing to target. |
| listingIndex | luaindex | The index of the house listing to target. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local listingData = {
    listingType = HOUSE_TOUR_LISTING_TYPE_EXTERIOR,
    listingIndex = 1
}
SetCustomerServiceTicketHouseListingTarget(listingData.listingType, listingData.listingIndex)
