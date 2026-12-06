+++
title = "GetNumSmithingResearchLines"
api_version = "101051"
category = "General"
+++

# GetNumSmithingResearchLines

Returns the number of research lines available for a specific crafting skill type.

## Signature

```lua
GetNumSmithingResearchLines(craftingSkillType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftingSkillType | [TradeskillType|#TradeskillType] | The crafting skill type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numLines | integer | The number of research lines for the specified crafting skill type. |

## Example

```lua
for researchLineIndex = 1, GetNumSmithingResearchLines(craftingType) do
    -- Process research line
end
