+++
title = "GetImperialStyleId"
api_version = "101051"
category = "General"
+++

# GetImperialStyleId

Returns the style ID for the Imperial style.

## Signature

```lua
GetImperialStyleId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| imperialStyleId | integer | The style ID for the Imperial style. |

## Example

```lua
local imperialStyleId = GetImperialStyleId()
if CanConvertToStyle(inventorySlot, imperialStyleId) then
    local imperialStyleName = GetItemStyleName(imperialStyleId)
end
