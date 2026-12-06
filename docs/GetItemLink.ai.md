+++
title = "GetItemLink"
api_version = "101051"
category = "General"
+++

# GetItemLink

Returns the item link string for the item in the specified bag and slot index, optionally formatted with a specific link style.

## Signature

```lua
GetItemLink(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID. |
| slotIndex | integer | The slot index. |
| linkStyle | [LinkStyle|#LinkStyle] | The link style. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string. |

## Example

```lua
local itemLink = GetItemLink(bagId, slotIndex)
