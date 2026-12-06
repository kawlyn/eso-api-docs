+++
title = "GetItemLinkGlyphMinLevels"
api_version = "101051"
category = "General"
+++

# GetItemLinkGlyphMinLevels

Returns the minimum level and champion point requirements for a glyph item link.

## Signature

```lua
GetItemLinkGlyphMinLevels(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link of the glyph. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| minLevel | integer:nilable | The minimum level required, or nil if not applicable. |
| minChampionPoints | integer:nilable | The minimum champion points required, or nil if not applicable. |

## Example

```lua
local minLevel, minChampionPoints = GetItemLinkGlyphMinLevels(itemLink)
if minLevel or minChampionPoints then
    -- Display requirements
end
