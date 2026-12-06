+++
title = "SetCustomerServiceTicketItemTargetByLink"
api_version = "101051"
category = "General"
+++

# SetCustomerServiceTicketItemTargetByLink

Sets the target of the current customer service ticket to the specified item link.

## Signature

```lua
SetCustomerServiceTicketItemTargetByLink(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to set as the target for the customer service ticket. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local itemLink = "itemLinkString"
SetCustomerServiceTicketItemTargetByLink(itemLink)
