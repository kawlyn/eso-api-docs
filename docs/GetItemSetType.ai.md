+++
title = "GetItemSetType"
api_version = "101051"
category = "General"
+++

# GetItemSetType

Returns the type of an item set based on the provided item set ID.

## Signature

```lua
GetItemSetType(itemSetId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the item set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| type | ItemSetType | The type of the item set. |

## Example

```lua
function ZO_ItemSetCollectionData:GetSetType()
    return GetItemSetType(self.itemSetId)
end
