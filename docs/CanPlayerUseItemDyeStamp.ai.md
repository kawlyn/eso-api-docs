+++
title = "CanPlayerUseItemDyeStamp"
api_version = "101051"
category = "General"
+++

# CanPlayerUseItemDyeStamp

Checks whether the player can use the specified dye stamp item.

## Signature

```lua
CanPlayerUseItemDyeStamp(*integer* _dyeStampId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| dyeStampId | integer | The ID of the dye stamp to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| dyeStampUseResult | [DyeStampUseResult] | The result of the check indicating if the player can use the dye stamp. |

## Example

```lua
local dyeStampId = 12345
local dyeStampUseResult = CanPlayerUseItemDyeStamp(dyeStampId)
if dyeStampUseResult == DYE_STAMP_USE_RESULT_NO_VALID_ITEMS then
    print("Requires equipment")
end
