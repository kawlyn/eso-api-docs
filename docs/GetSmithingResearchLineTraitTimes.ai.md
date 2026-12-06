+++
title = "GetSmithingResearchLineTraitTimes"
api_version = "101051"
category = "General"
+++

# GetSmithingResearchLineTraitTimes

Retrieves the total duration and the remaining time in seconds for a specific trait research in a given crafting line.

## Signature

```lua
GetSmithingResearchLineTraitTimes(*[TradeskillType|#TradeskillType]* _craftingSkillType_, *luaindex* _researchLineIndex_, *luaindex* _traitIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftingSkillType | [TradeskillType|#TradeskillType] | The type of crafting skill (e.g., Smithing). |
| researchLineIndex | luaindex | The index of the research line. |
| traitIndex | luaindex | The index of the trait being researched. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| duration | integer:nilable | The total duration of the research in seconds, or nil if not currently researching. |
| timeRemainingSecs | integer:nilable | The time remaining in seconds until the research completes, or nil if not currently researching. |

## Example

```lua
local durationSecs, timeRemainingSecs = GetSmithingResearchLineTraitTimes(TRADESKILL_SMITHING, 1, 0)
