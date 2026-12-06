+++
title = "GetGuildSpecificItemLink"
api_version = "101051"
category = "Guilds"
+++

# GetGuildSpecificItemLink

Returns the item link for a specific guild item slot.

## Signature

```lua
GetGuildSpecificItemLink(*luaindex* _index_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The slot index of the guild item. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the link to return. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string. |

## Example

```lua
local link = GetGuildSpecificItemLink(slotIndex, LINK_STYLE_SHORT)
