+++
title = "GetHeraldryCrestStyleInfo"
api_version = "101051"
category = "General"
+++

# GetHeraldryCrestStyleInfo

Returns the localized name and icon path for a heraldry crest style given a category index and a style index.

## Signature

```lua
GetHeraldryCrestStyleInfo(*luaindex* _categoryIndex_, *luaindex* _styleIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | The index of the heraldry crest category. |
| styleIndex | luaindex | The index of the specific crest style within the category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| styleName | string | The localized name of the crest style. |
| icon | textureName | The path to the icon texture for the crest style. |

## Example

```lua
local _, iconPath = GetHeraldryCrestStyleInfo(categoryIndex, styleIndex)
