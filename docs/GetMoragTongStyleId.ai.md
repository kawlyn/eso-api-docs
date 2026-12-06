+++
title = "GetMoragTongStyleId"
api_version = "101051"
category = "General"
+++

# GetMoragTongStyleId

Returns the style ID for the Morag Tong style.

## Signature

```lua
GetMoragTongStyleId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| moragTongStyleId | integer | The style ID for the Morag Tong style. |

## Example

```lua
local moragTongStyleId = GetMoragTongStyleId()
if CanConvertToStyle(inventorySlot, moragTongStyleId) then
    local moragStyleName = GetItemStyleName(moragTongStyleId)
end
