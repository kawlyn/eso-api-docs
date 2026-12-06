+++
title = "GetItemLinkCombinationDescription"
api_version = "101051"
category = "General"
+++

# GetItemLinkCombinationDescription

Returns the description of the item combination for the specified item link.

## Signature

```lua
GetItemLinkCombinationDescription(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to get the combination description for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| combinationDescription | string | The description of the item combination. |

## Example

```lua
local itemLink = "someItemLinkString"
local description = GetItemLinkCombinationDescription(itemLink)
if description ~= "" then
    -- Handle the description
end
