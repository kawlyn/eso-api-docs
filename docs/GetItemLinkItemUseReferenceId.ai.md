+++
title = "GetItemLinkItemUseReferenceId"
api_version = "101051"
category = "General"
+++

# GetItemLinkItemUseReferenceId

Retrieves the reference ID associated with the item's use type.

## Signature

```lua
GetItemLinkItemUseReferenceId(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to inspect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| onUseReferenceId | integer | The reference ID of the item's use type. |

## Example

```lua
local itemLink = "itemlinkstring"
local craftedAbilityId = GetItemLinkItemUseReferenceId(itemLink)
