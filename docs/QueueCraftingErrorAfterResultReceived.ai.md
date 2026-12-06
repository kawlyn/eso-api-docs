+++
title = "QueueCraftingErrorAfterResultReceived"
api_version = "101051"
category = "General"
+++

# QueueCraftingErrorAfterResultReceived

Queues a crafting error message to be displayed after the crafting result is received.

## Signature

```lua
QueueCraftingErrorAfterResultReceived(*[TradeskillResult|#TradeskillResult]* _craftingResult_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftingResult | TradeskillResult | The specific crafting error result to queue. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
QueueCraftingErrorAfterResultReceived(CRAFTING_RESULT_TOO_MANY_CRAFTING_INPUTS)
