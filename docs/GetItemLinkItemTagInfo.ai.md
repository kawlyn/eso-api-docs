+++
title = "GetItemLinkItemTagInfo"
api_version = "101051"
category = "General"
+++

# GetItemLinkItemTagInfo

Retrieves the description and category of a specific item tag from an item link.

## Signature

```lua
GetItemLinkItemTagInfo(string itemLink, luaindex itemTagIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to inspect. |
| itemTagIndex | luaindex | The index of the item tag to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemTagDescription | string | The description of the item tag. |
| itemTagCategory | [ItemTagCategory|#ItemTagCategory] | The category of the item tag. |

## Example

```lua
local itemLink = "some_item_link_string"
local numItemTags = 3

for i = 1, numItemTags do
    local itemTagDescription, itemTagCategory = GetItemLinkItemTagInfo(itemLink, i)
    if itemTagDescription ~= "" then
        print(itemTagDescription)
    end
end
