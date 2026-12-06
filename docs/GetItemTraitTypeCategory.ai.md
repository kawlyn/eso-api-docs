+++
title = "GetItemTraitTypeCategory"
api_version = "101051"
category = "General"
+++

# GetItemTraitTypeCategory

Returns the category of a given item trait type.

## Signature

```lua
GetItemTraitTypeCategory([ItemTraitType|#ItemTraitType] itemTraitType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemTraitType | ItemTraitType | The trait type to categorize. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemTraitTypeCategory | ItemTraitTypeCategory | The category of the trait type. |

## Example

```lua
local traitCategory = GetItemTraitTypeCategory(ITEM_TRAIT_TYPE_WEAPON)
