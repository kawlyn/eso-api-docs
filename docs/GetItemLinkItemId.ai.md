+++
title = "GetItemLinkItemId"
api_version = "101051"
category = "General"
+++

# GetItemLinkItemId

Returns the unique identifier of the item represented by the provided item link string.

## Signature

```lua
GetItemLinkItemId(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to parse. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemId | integer | The unique identifier of the item. |

## Example

```lua
local itemId = GetItemLinkItemId(itemLink)
if IsItemSetCollectionPieceUnlocked(itemId) then
    topSubsection:AddLine(GetString(SI_ITEM_FORMAT_STR_SET_COLLECTION_PIECE_UNLOCKED), self:GetStyle("itemSetCollection"))
end
