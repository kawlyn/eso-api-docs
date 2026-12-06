+++
title = "GetLastCraftingResultItemLink"
api_version = "101051"
category = "General"
+++

# GetLastCraftingResultItemLink

Returns the item link string for a specific crafting result index using the specified link style.

## Signature

```lua
GetLastCraftingResultItemLink(luaindex resultIndex, LinkStyle linkStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| resultIndex | luaindex | The index of the crafting result. |
| linkStyle | LinkStyle | The style of the link to return. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string for the specified result. |

## Example

```lua
local link = GetLastCraftingResultItemLink(1, LINK_STYLE_SHORT)
