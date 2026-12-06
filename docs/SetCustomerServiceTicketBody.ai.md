+++
title = "SetCustomerServiceTicketBody"
api_version = "101051"
category = "General"
+++

# SetCustomerServiceTicketBody

Sets the body text for a customer service ticket.

## Signature

```lua
SetCustomerServiceTicketBody(*string* _body_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| body | string | The text content for the customer service ticket body. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetCustomerServiceTicketBody(self.description:GetText())
