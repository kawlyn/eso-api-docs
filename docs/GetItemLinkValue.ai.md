+++
title = "GetItemLinkValue"
api_version = "101051"
category = "General"
+++

# GetItemLinkValue

Returns the value of an item link, optionally considering item conditions.

## Signature

```lua
GetItemLinkValue(string itemLink, bool considerCondition)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string. |
| considerCondition | bool | If true, considers item conditions like soulbound status; if false, ignores them. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| value | integer | The value of the item link. |

## Example

```lua
local itemLink = "someItemLinkString"
local considerCondition = true
local value = GetItemLinkValue(itemLink, not considerCondition)
local effectiveValue = GetItemLinkValue(itemLink, considerCondition)
