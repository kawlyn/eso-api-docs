+++
title = "GetHeraldryBackgroundCategoryInfo"
api_version = "101051"
category = "General"
+++

# GetHeraldryBackgroundCategoryInfo

Returns the category name and icon for a heraldry background category at the specified index.

## Signature

```lua
GetHeraldryBackgroundCategoryInfo(*luaindex* _categoryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | The index of the heraldry background category to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryName | string | The name of the heraldry background category. |
| icon | textureName | The icon associated with the heraldry background category. |

## Example

```lua
local catName, upIcon = GetHeraldryBackgroundCategoryInfo(1)
