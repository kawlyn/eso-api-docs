+++
title = "SetItemSetCollectionPieceLink"
api_version = "101051"
category = "General"
+++

# SetItemSetCollectionPieceLink

Sets the tooltip lines for an item set collection piece link.

## Signature

```lua
SetItemSetCollectionPieceLink(string link, bool hideTrait)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link to display in the tooltip. |
| hideTrait | bool | Whether to hide trait information in the tooltip. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local tooltip = WINDOW_MANAGER:GetTopLevelControl()
tooltip:SetItemSetCollectionPieceLink("itemLinkString", false)
