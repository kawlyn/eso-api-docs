+++
title = "GetItemTraitInformationFromItemLink"
api_version = "101051"
category = "General"
+++

# GetItemTraitInformationFromItemLink

Returns trait information for an item link.

## Signature

```lua
GetItemTraitInformationFromItemLink(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemTraitInformation | ItemTraitInformation | Trait information for the item link. |

## Example

```lua
local itemLink = GetStoreItemLink(entryIndex)
local traitInformation = GetItemTraitInformationFromItemLink(itemLink)
local sellInformation = GetItemLinkSellInformation(itemLink)
