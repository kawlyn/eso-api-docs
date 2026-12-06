+++
title = "IsItemLinkLockedSetPiece"
api_version = "101051"
category = "General"
+++

# IsItemLinkLockedSetPiece

Checks if the provided item link represents a locked set piece.

## Signature

```lua
IsItemLinkLockedSetPiece(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isLockedSetPiece | bool | True if the item link is a locked set piece, otherwise false. |

## Example

```lua
local isLockedSetPiece = IsItemLinkLockedSetPiece(itemLink)
if isLockedSetPiece then
    statusIconControl:AddIcon(LOCKED_SET_PIECE_ICON_TEXTURE)
end
