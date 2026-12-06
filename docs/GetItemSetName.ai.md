+++
title = "GetItemSetName"
api_version = "101051"
category = "General"
+++

# GetItemSetName

Returns the name of the item set associated with the provided item set ID.

## Signature

```lua
GetItemSetName(*integer* _itemSetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the item set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the item set. |

## Example

```lua
local setName = GetItemSetName(12345)
