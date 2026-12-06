+++
title = "GetHeraldryBackgroundStyleInfo"
api_version = "101051"
category = "General"
+++

# GetHeraldryBackgroundStyleInfo

Returns the localized name and icon for a specific heraldry background style based on the provided category and style indices.

## Signature

```lua
GetHeraldryBackgroundStyleInfo(luaindex categoryIndex, luaindex styleIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | The index of the heraldry background category. |
| styleIndex | luaindex | The index of the heraldry background style within the category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| styleName | string | The localized name of the heraldry background style. |
| icon | textureName | The texture name for the heraldry background style icon. |

## Example

```lua
local styleName, icon = GetHeraldryBackgroundStyleInfo(1, 1)
