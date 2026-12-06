+++
title = "GetItemLinkTraitCategory"
api_version = "101051"
category = "General"
+++

# GetItemLinkTraitCategory

Returns the trait type category of the specified item link.

## Signature

```lua
GetItemLinkTraitCategory(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemTraitTypeCategory | [ItemTraitTypeCategory] | The trait type category of the item link. |

## Example

```lua
local category = GetItemLinkTraitCategory(itemLink)
