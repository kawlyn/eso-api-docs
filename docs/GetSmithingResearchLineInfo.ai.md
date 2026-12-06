+++
title = "GetSmithingResearchLineInfo"
api_version = "101051"
category = "General"
+++

# GetSmithingResearchLineInfo

Retrieves information about a specific research line in the Smithing crafting skill, including its name, icon, number of traits, and time required for the next research.

## Signature

```lua
GetSmithingResearchLineInfo(*[TradeskillType|#TradeskillType]* _craftingSkillType_, *luaindex* _researchLineIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftingSkillType | [TradeskillType|#TradeskillType] | The crafting skill type. |
| researchLineIndex | luaindex | The index of the research line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the research line. |
| icon | textureName | The texture name for the research line. |
| numTraits | integer | The number of traits in the research line. |
| timeRequiredForNextResearchSecs | integer | The time required for the next research in seconds. |

## Example

```lua
local craftingType = SMIITHING
for researchLineIndex = 1, GetNumSmithingResearchLines(craftingType) do
    local name, icon, numTraits, timeRequiredForNextResearchSecs = GetSmithingResearchLineInfo(craftingType, researchLineIndex)
    if numTraits > 0 then
        -- Check if currently researching
    end
end
