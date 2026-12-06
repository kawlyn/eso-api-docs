+++
title = "GetItemLinkCondition"
api_version = "101051"
category = "General"
+++

# GetItemLinkCondition

Returns the condition percentage of the specified item link.

## Signature

```lua
GetItemLinkCondition(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| conditionPercent | integer | The current condition percentage of the item. |

## Example

```lua
local condition = GetItemLinkCondition(itemLink)
