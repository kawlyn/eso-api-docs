+++
title = "DeleteGift"
api_version = "101051"
category = "General"
+++

# DeleteGift

Deletes a gift from the inventory using the specified gift ID.

## Signature

```lua
DeleteGift(*id64* _giftId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| giftId | id64 | The unique identifier of the gift to delete. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local giftId = 123456789012345678
DeleteGift(giftId)
