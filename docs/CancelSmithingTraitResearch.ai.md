+++
title = "CancelSmithingTraitResearch"
api_version = "101051"
category = "General"
+++

# CancelSmithingTraitResearch

Cancels the research progress for a specific trait within a crafting research line.

## Signature

```lua
CancelSmithingTraitResearch(*[TradeskillType|#TradeskillType]* _tradeskillType_, *luaindex* _researchLineIndex_, *luaindex* _traitIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tradeskillType | [TradeskillType|#TradeskillType] | The type of crafting profession. |
| researchLineIndex | luaindex | The index of the research line. |
| traitIndex | luaindex | The index of the trait. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local data = {
    craftingType = TRADESKILL_TYPE_SMITHING,
    researchLineIndex = 1,
    traitIndex = 1
}
CancelSmithingTraitResearch(data.craftingType, data.researchLineIndex, data.traitIndex)
