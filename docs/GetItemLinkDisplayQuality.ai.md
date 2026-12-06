+++
title = "GetItemLinkDisplayQuality"
api_version = "101051"
category = "General"
+++

# GetItemLinkDisplayQuality

Returns the display quality of an item link, which determines the item's visual style in tooltips.

## Signature

```lua
GetItemLinkDisplayQuality(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to inspect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayQuality | [ItemDisplayQuality](#ItemDisplayQuality) | The display quality of the item. |

## Example

```lua
local displayQuality = GetItemLinkDisplayQuality(itemLink)
