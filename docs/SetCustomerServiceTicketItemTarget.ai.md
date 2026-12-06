+++
title = "SetCustomerServiceTicketItemTarget"
api_version = "101051"
category = "General"
+++

# SetCustomerServiceTicketItemTarget

Sets the target item for a customer service ticket using the provided item name and ID.

## Signature

```lua
SetCustomerServiceTicketItemTarget(string itemName, integer itemId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemName | string | The name of the item. |
| itemId | integer | The ID of the item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetCustomerServiceTicketItemTarget(self:GetDetailsText())
