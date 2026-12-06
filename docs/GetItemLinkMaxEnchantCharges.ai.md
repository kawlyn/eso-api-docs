+++
title = "GetItemLinkMaxEnchantCharges"
api_version = "101051"
category = "General"
+++

# GetItemLinkMaxEnchantCharges

Returns the maximum number of enchant charges for the specified item link.

## Signature

```lua
GetItemLinkMaxEnchantCharges(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxCharges | integer | The maximum number of enchant charges. |

## Example

```lua
local itemLink = "someItemLinkString"
local maxCharges = GetItemLinkMaxEnchantCharges(itemLink)
print("Maximum enchant charges: " .. maxCharges)
