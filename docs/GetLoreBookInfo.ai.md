+++
title = "GetLoreBookInfo"
api_version = "101051"
category = "General"
+++

# GetLoreBookInfo

Retrieves information about a specific lore book, including its title, icon, known status, and unique identifier.

## Signature

```lua
GetLoreBookInfo(*luaindex* _categoryIndex_, *luaindex* _collectionIndex_, *luaindex* _bookIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | The index of the lore book category. |
| collectionIndex | luaindex | The index of the lore book collection. |
| bookIndex | luaindex | The index of the specific lore book within the collection. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| title | string | The title of the lore book. |
| icon | textureName | The texture name for the lore book icon. |
| known | bool | True if the player knows the lore book; otherwise false. |
| bookId | integer | The unique identifier for the lore book. |

## Example

```lua
local title, icon, known = GetLoreBookInfo(1, 1, 1)
