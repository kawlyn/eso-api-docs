+++
title = "GetStoreItemLink"
api_version = "101051"
category = "General"
+++

# GetStoreItemLink

Retrieves the item link for a store entry at the specified index with the specified link style.

## Signature

```lua
GetStoreItemLink(luaindex entryIndex, [LinkStyle|#LinkStyle] linkStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the store entry. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the link. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string. |

## Example

```lua
local itemLink = GetStoreItemLink(entryIndex)
