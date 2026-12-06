+++
title = "IsSmithingCraftingType"
api_version = "101051"
category = "General"
+++

# IsSmithingCraftingType

Checks if the provided crafting type is a smithing type.

## Signature

```lua
IsSmithingCraftingType(*[TradeskillType|#TradeskillType]* _tradeskillType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tradeskillType | [TradeskillType|#TradeskillType] | The crafting type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSmithingType | bool | True if the crafting type is a smithing type, false otherwise. |

## Example

```lua
if IsSmithingCraftingType(craftingType) then
    -- Only display extraction-related messaging for operations that produce items.
    if self.craftingProcessProducesItems then
        -- No results from gear deconstruction
        local failedExtractionStringId, failedExtractionSoundName = GetFailedSmithingExtractionResultInfo(craftingType)
    end
end
