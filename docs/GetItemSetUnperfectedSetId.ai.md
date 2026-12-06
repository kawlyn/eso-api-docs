+++
title = "GetItemSetUnperfectedSetId"
api_version = "101051"
category = "General"
+++

# GetItemSetUnperfectedSetId

Returns the ID of the unperfected version of the specified item set.

## Signature

```lua
GetItemSetUnperfectedSetId(*integer* _itemSetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the item set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unperfectedSetId | integer | The ID of the unperfected version of the item set, or 0 if the set is perfect. |

## Example

```lua
local unperfectedId = GetItemSetUnperfectedSetId(12345)
