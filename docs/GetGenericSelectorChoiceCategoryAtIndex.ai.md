+++
title = "GetGenericSelectorChoiceCategoryAtIndex"
api_version = "101051"
category = "General"
+++

# GetGenericSelectorChoiceCategoryAtIndex

Retrieves the category of a generic selector choice at a specific index.

## Signature

```lua
GetGenericSelectorChoiceCategoryAtIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the generic selector choice. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| category | [GenericSelectorChoiceCategory|#GenericSelectorChoiceCategory] | The category of the generic selector choice at the specified index. |

## Example

```lua
local category = GetGenericSelectorChoiceCategoryAtIndex(1)
local categoryName = GetString("SI_GENERICSELECTORCHOICECATEGORY", category)
