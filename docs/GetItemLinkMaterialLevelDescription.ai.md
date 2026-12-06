+++
title = "GetItemLinkMaterialLevelDescription"
api_version = "101051"
category = "General"
+++

# GetItemLinkMaterialLevelDescription

Returns a localized string describing the material level of the specified item link.

## Signature

```lua
GetItemLinkMaterialLevelDescription(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| levelsDescription | string | A localized string describing the material level of the item. |

## Example

```lua
local itemLink = "someItemLinkString"
local levelsDescription = GetItemLinkMaterialLevelDescription(itemLink)
if levelsDescription ~= "" then
    print(levelsDescription)
end
