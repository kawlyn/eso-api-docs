+++
title = "GetPendingAttributeRespecScrollItemLink"
api_version = "101051"
category = "General"
+++

# GetPendingAttributeRespecScrollItemLink

Returns the item link for the pending attribute respec scroll.

## Signature

```lua
GetPendingAttributeRespecScrollItemLink()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | Returns the item link for the pending attribute respec scroll. |

## Example

```lua
local scrollItemLink = GetPendingAttributeRespecScrollItemLink()
local scrollName = GetItemLinkName(scrollItemLink)
