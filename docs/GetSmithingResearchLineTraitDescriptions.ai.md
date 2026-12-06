+++
title = "GetSmithingResearchLineTraitDescriptions"
api_version = "101051"
category = "General"
+++

# GetSmithingResearchLineTraitDescriptions

Retrieves the description, research source description, and material source description for a specific trait within a smithing research line.

## Signature

```lua
GetSmithingResearchLineTraitDescriptions(*[TradeskillType|#TradeskillType]* _craftingSkillType_, *luaindex* _researchLineIndex_, *luaindex* _traitIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftingSkillType | [TradeskillType|#TradeskillType] | None |
| researchLineIndex | luaindex | None |
| traitIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| traitDescription | string | None |
| traitResearchSourceDescription | string | None |
| traitMaterialSourceDescription | string | None |

## Example

```lua
slotControl.traitDescription, slotControl.traitResearchSourceDescription, slotControl.traitMaterialSourceDescription = GetSmithingResearchLineTraitDescriptions(craftingType, researchLineIndex, traitIndex)
