+++
title = "GetItemLinkFunctionalQuality"
api_version = "101051"
category = "General"
+++

# GetItemLinkFunctionalQuality

Returns the functional quality of the specified item link.

## Signature

```lua
GetItemLinkFunctionalQuality(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| functionalQuality | ItemQuality | The functional quality of the item. |

## Example

```lua
local itemFunctionalQuality = GetItemLinkFunctionalQuality(itemLink)
