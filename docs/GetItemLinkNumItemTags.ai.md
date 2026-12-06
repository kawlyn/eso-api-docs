+++
title = "GetItemLinkNumItemTags"
api_version = "101051"
category = "General"
+++

# GetItemLinkNumItemTags

Returns the number of item tags associated with the provided item link.

## Signature

```lua
GetItemLinkNumItemTags(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numItemTags | integer | The number of item tags. |

## Example

```lua
local numItemTags = GetItemLinkNumItemTags(itemLink)
