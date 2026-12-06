+++
title = "ReadLoreBook"
api_version = "101051"
category = "General"
+++

# ReadLoreBook

Reads the content of a lore book and returns the body text, medium ID, and title visibility flag.

## Signature

```lua
ReadLoreBook(*luaindex* _categoryIndex_, *luaindex* _collectionIndex_, *luaindex* _bookIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | None |
| collectionIndex | luaindex | None |
| bookIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| body | string | None |
| mediumId | integer | None |
| showTitle | bool | None |

## Example

```lua
local body, medium, showTitle = ReadLoreBook(categoryIndex, collectionIndex, bookIndex)
