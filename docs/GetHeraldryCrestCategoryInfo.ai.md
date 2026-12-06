+++
title = "GetHeraldryCrestCategoryInfo"
api_version = "101051"
category = "General"
+++

# GetHeraldryCrestCategoryInfo

Retrieves the name and icon for a specific heraldry crest category index.

## Signature

```lua
GetHeraldryCrestCategoryInfo(luaindex categoryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | The index of the heraldry crest category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryName | string | The name of the heraldry crest category. |
| icon | textureName | The texture name for the category icon. |

## Example

```lua
local catName, icon = GetHeraldryCrestCategoryInfo(1)
