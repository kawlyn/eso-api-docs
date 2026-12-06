+++
title = "GemifyItem"
api_version = "101051"
category = "General"
+++

# GemifyItem

Converts an item into gems.

## Signature

```lua
GemifyItem(*integer* _itemId_, *integer* _howMany_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemId | integer | The ID of the item to convert. |
| howMany | integer | The number of items to convert. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
GemifyItem(12345, 5)
