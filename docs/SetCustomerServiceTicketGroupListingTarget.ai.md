+++
title = "SetCustomerServiceTicketGroupListingTarget"
api_version = "101051"
category = "Group & Instance"
+++

# SetCustomerServiceTicketGroupListingTarget

Sets the target group listing for a customer service ticket submission.

## Signature

```lua
SetCustomerServiceTicketGroupListingTarget(*luaindex* _groupListingIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| groupListingIndex | luaindex | The index of the group listing to target for the ticket submission. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local listingData = { listingIndex = 1 }
SetCustomerServiceTicketGroupListingTarget(listingData.listingIndex)
