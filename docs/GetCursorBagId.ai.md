+++
title = "GetCursorBagId"
api_version = "101051"
category = "General"
+++

# GetCursorBagId

Returns the bag ID of the item currently held in the cursor.

## Signature

```lua
GetCursorBagId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| originatingBagId | [Bag|#Bag]:nilable | The bag ID of the item currently held in the cursor. |

## Example

```lua
local sourceBag = GetCursorBagId()
if sourceBag == BAG_VIRTUAL then
    print("Item is from the craft bag")
end
