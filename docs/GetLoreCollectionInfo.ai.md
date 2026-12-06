+++
title = "GetLoreCollectionInfo"
api_version = "101051"
category = "General"
+++

# GetLoreCollectionInfo

Returns information about a specific lore collection, including its name, description, book count, and visibility status.

## Signature

```lua
GetLoreCollectionInfo(*luaindex* _categoryIndex_, *luaindex* _collectionIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | Index of the lore category. |
| collectionIndex | luaindex | Index of the lore collection within the category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | Name of the collection. |
| description | string | Description of the collection. |
| numKnownBooks | integer | Number of books known in the collection. |
| totalBooks | integer | Total number of books in the collection. |
| hidden | bool | Whether the collection is hidden. |
| gamepadIcon | textureName | Texture name for the gamepad icon. |
| collectionId | integer | Unique ID of the collection. |

## Example

```lua
local collectionName, description, numKnownBooks, totalBooks, hidden = GetLoreCollectionInfo(1, 1)
if not hidden then
    d(collectionName)
end
