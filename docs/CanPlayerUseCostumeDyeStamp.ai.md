+++
title = "CanPlayerUseCostumeDyeStamp"
api_version = "101051"
category = "General"
+++

# CanPlayerUseCostumeDyeStamp

Checks if the player can use a specific costume dye stamp and returns a result indicating the outcome.

## Signature

```lua
CanPlayerUseCostumeDyeStamp(dyeStampId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| dyeStampId | integer | The ID of the costume dye stamp to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| dyeStampUseResult | [DyeStampUseResult] | A result indicating whether the player can use the dye stamp or why they cannot. |

## Example

```lua
local dyeStampUseResult = CanPlayerUseCostumeDyeStamp(dyeStampId)
if dyeStampUseResult == DYE_STAMP_USE_RESULT_NONE then
    -- Logic to proceed with use
end
