+++
title = "GetItemLinkNumEnchantCharges"
api_version = "101051"
category = "General"
+++

# GetItemLinkNumEnchantCharges

Retrieves the number of remaining enchant charges for a specified item link.

## Signature

```lua
GetItemLinkNumEnchantCharges(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCharges | integer | The number of remaining charges. |

## Example

```lua
local charges = forceFullDurability and maxCharges or GetItemLinkNumEnchantCharges(itemLink)
