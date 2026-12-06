+++
title = "GetItemLinkTraitType"
api_version = "101051"
category = "General"
+++

# GetItemLinkTraitType

Returns the trait type of an item link.

## Signature

```lua
GetItemLinkTraitType(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemTraitType | ItemTraitType | The trait type of the item link. |

## Example

```lua
local traitType = GetItemLinkTraitType(itemLink)
