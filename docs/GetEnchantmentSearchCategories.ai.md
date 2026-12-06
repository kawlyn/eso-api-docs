+++
title = "GetEnchantmentSearchCategories"
api_version = "101051"
category = "General"
+++

# GetEnchantmentSearchCategories

Returns a table of integers representing the enchantment search categories for the specified item type.

## Signature

```lua
GetEnchantmentSearchCategories([ItemType|#ItemType] itemType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemType | [ItemType|#ItemType] | The item type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| category | integer | A table of integers representing the enchantment search categories. |

## Example

```lua
local glyphItemType = ITEMTYPE_GLYPH_WEAPON
local enchantmentCategories = {GetEnchantmentSearchCategories(glyphItemType)}
for _, enchantmentSearchCategory in ipairs(enchantmentCategories) do
    print(GetString("SI_ENCHANTMENTSEARCHCATEGORYTYPE", enchantmentSearchCategory))
end
