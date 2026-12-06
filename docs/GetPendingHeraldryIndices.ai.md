+++
title = "GetPendingHeraldryIndices"
api_version = "101051"
category = "General"
+++

# GetPendingHeraldryIndices

Returns the indices for the currently selected background and crest heraldry components.

## Signature

```lua
GetPendingHeraldryIndices()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| backgroundCategoryIndex | luaindex | The index of the selected background category. |
| backgroundStyleIndex | luaindex | The index of the selected background style. |
| backgroundPrimaryColorIndex | luaindex | The index of the selected primary background color. |
| backgroundSecondaryColorIndex | luaindex | The index of the selected secondary background color. |
| crestCategoryIndex | luaindex | The index of the selected crest category. |
| crestStyleIndex | luaindex | The index of the selected crest style. |
| crestColorIndex | luaindex | The index of the selected crest color. |

## Example

```lua
local backgroundCategory, backgroundStyle, backgroundPrimaryColor, backgroundSecondaryColor, crestCategory, crestStyle, crestColor = GetPendingHeraldryIndices()
