+++
title = "GetEnchantSearchCategoryType"
api_version = "101051"
category = "General"
+++

# GetEnchantSearchCategoryType

Returns the search category type for a given enchantment ID.

## Signature

```lua
GetEnchantSearchCategoryType(*integer* _enchantId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| enchantId | integer | The ID of the enchantment. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| searchCategory | EnchantmentSearchCategoryType | The search category type of the enchantment. |

## Example

```lua
local enchantId = GetItemLinkFinalEnchantId(itemLink)
local searchCategory = GetEnchantSearchCategoryType(enchantId)
