+++
title = "SetCustomerServiceTicketCategory"
api_version = "101051"
category = "General"
+++

# SetCustomerServiceTicketCategory

Sets the category for the current customer service ticket.

## Signature

```lua
SetCustomerServiceTicketCategory(*integer* _category_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| category | integer | The category ID to assign to the ticket. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetCustomerServiceTicketCategory(self:GetSelectedTicketCategory())
