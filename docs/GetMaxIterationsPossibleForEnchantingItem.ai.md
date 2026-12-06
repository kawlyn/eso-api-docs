+++
title = "GetMaxIterationsPossibleForEnchantingItem"
api_version = "101051"
category = "General"
+++

# GetMaxIterationsPossibleForEnchantingItem

Returns the maximum number of iterations possible for an enchanting item and the reason for the limit.

## Signature

```lua
GetMaxIterationsPossibleForEnchantingItem(*[Bag|#Bag]* _potencyRuneBagId_, *integer* _potencyRuneSlotIndex_, *[Bag|#Bag]* _essenceRuneBagId_, *integer* _essenceRuneSlotIndex_, *[Bag|#Bag]* _aspectRuneBagId_, *integer* _aspectRuneSlotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| potencyRuneBagId | [Bag|#Bag] | Bag ID for the potency rune. |
| potencyRuneSlotIndex | integer | Slot index for the potency rune. |
| essenceRuneBagId | [Bag|#Bag] | Bag ID for the essence rune. |
| essenceRuneSlotIndex | integer | Slot index for the essence rune. |
| aspectRuneBagId | [Bag|#Bag] | Bag ID for the aspect rune. |
| aspectRuneSlotIndex | integer | Slot index for the aspect rune. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numIterations | integer | The maximum number of iterations possible. |
| limitReason | [TradeskillResult|#TradeskillResult] | The result code explaining why the enchanting process is limited. |

## Example

```lua
local maxIterations, craftingResult = GetMaxIterationsPossibleForEnchantingItem(self:GetAllCraftingBagAndSlots())
return maxIterations ~= 0, GetString("SI_TRADESKILLRESULT", craftingResult)
