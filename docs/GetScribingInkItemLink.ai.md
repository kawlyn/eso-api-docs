+++
title = "GetScribingInkItemLink"
api_version = "101051"
category = "General"
+++

# GetScribingInkItemLink

Returns the item link for the scribing ink, optionally formatted with a specific link style.

## Signature

```lua
GetScribingInkItemLink(linkStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| linkStyle | LinkStyle | The style of the item link to return. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link for the scribing ink. |

## Example

```lua
local g_inkItemLink
local function GetInkItemLink()
    if g_inkItemLink == nil then
        g_inkItemLink = GetScribingInkItemLink()
    end
    return g_inkItemLink
end
