+++
title = "GetItemLinkShowItemStyleInTooltip"
api_version = "101051"
category = "General"
+++

# GetItemLinkShowItemStyleInTooltip

Checks whether the item style should be displayed in the tooltip for the specified item link.

## Signature

```lua
GetItemLinkShowItemStyleInTooltip(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| showInTooltip | bool | True if the item style should be shown in the tooltip, false otherwise. |

## Example

```lua
local itemLink = "itemlinkstring"
local showInTooltip = GetItemLinkShowItemStyleInTooltip(itemLink)
if showInTooltip then
    -- logic to display item style
end
