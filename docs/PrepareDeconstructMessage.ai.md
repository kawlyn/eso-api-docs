+++
title = "PrepareDeconstructMessage"
api_version = "101051"
category = "General"
+++

# PrepareDeconstructMessage

Prepares a message for deconstructing items by resetting the message buffer before adding items.

## Signature

```lua
PrepareDeconstructMessage()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function ZO_SharedSmithingExtraction:ExtractSingle()
    PrepareDeconstructMessage()

    local bagId, slotIndex = self.extractionSlot:GetItemBagAndSlot(1)
    local quantity = self:IsInRefineMode() and GetRequiredSmithingRefinementStackSize() or 1
    if AddItemToDeconstructMessage(bagId, slotIndex, quantity) then
        SendDeconstructMessage()
    end
end
