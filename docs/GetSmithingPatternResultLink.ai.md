+++
title = "GetSmithingPatternResultLink"
api_version = "101051"
category = "General"
+++

# GetSmithingPatternResultLink

Returns the item link for a smithing pattern result based on the provided crafting parameters.

## Signature

```lua
GetSmithingPatternResultLink(luaindex patternIndex, luaindex materialIndex, integer materialQuantity, integer itemStyleId, luaindex traitIndex, [LinkStyle|#LinkStyle] linkStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patternIndex | luaindex | None |
| materialIndex | luaindex | None |
| materialQuantity | integer | None |
| itemStyleId | integer | None |
| traitIndex | luaindex | None |
| linkStyle | [LinkStyle|#LinkStyle] | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | None |

## Example

```lua
local itemLink = GetSmithingPatternResultLink(patternIndex, materialIndex, materialQuantity, styleIndex, traitIndex)
