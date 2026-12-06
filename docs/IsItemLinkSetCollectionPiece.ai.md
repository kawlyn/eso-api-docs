+++
title = "IsItemLinkSetCollectionPiece"
api_version = "101051"
category = "General"
+++

# IsItemLinkSetCollectionPiece

Checks if the provided item link is a set collection piece.

## Signature

```lua
IsItemLinkSetCollectionPiece(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSetCollectionPiece | bool | True if the item link is a set collection piece, false otherwise. |

## Example

```lua
if IsItemLinkSetCollectionPiece(itemLink) then
    -- Handle set collection piece logic
end
