+++
title = "GetItemLinkRequiredLevel"
api_version = "101051"
category = "General"
+++

# GetItemLinkRequiredLevel

Retrieves the minimum level required to use an item specified by its item link.

## Signature

```lua
GetItemLinkRequiredLevel(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link of the item to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiredLevel | integer | The minimum level required to use the item. |

## Example

```lua
local itemLink = "some_item_link_string"
local requiredLevel = GetItemLinkRequiredLevel(itemLink)
