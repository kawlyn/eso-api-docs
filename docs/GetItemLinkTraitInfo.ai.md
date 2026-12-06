+++
title = "GetItemLinkTraitInfo"
api_version = "101051"
category = "General"
+++

# GetItemLinkTraitInfo

Returns the trait type and description for a given item link.

## Signature

```lua
GetItemLinkTraitInfo(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to inspect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| traitType | [ItemTraitType|#ItemTraitType] | The type of trait on the item. |
| traitDescription | string | The description of the trait. |

## Example

```lua
local traitType, traitDescription = GetItemLinkTraitInfo(itemLink)
