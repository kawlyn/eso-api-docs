+++
title = "GetItemLinkEnchantInfo"
api_version = "101051"
category = "General"
+++

# GetItemLinkEnchantInfo

Returns information about the enchantment on an item link, including whether it has charges, the header, and the description.

## Signature

```lua
GetItemLinkEnchantInfo(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to inspect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasCharges | bool | Indicates if the item has enchant charges. |
| enchantHeader | string | The header text for the enchant. |
| enchantDescription | string | The description text of the enchant. |

## Example

```lua
local hasEnchant, enchantHeader, enchantDescription = GetItemLinkEnchantInfo(itemLink)
