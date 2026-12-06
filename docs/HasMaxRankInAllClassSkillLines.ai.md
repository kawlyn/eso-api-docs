+++
title = "HasMaxRankInAllClassSkillLines"
api_version = "101051"
category = "General"
+++

# HasMaxRankInAllClassSkillLines

Returns true if the player has reached the maximum rank in every class skill line.

## Signature

```lua
HasMaxRankInAllClassSkillLines()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasMaxRankInAllClassSkillLines | bool | Returns true if the player has reached the maximum rank in every class skill line. |

## Example

```lua
if HasMaxRankInAllClassSkillLines() then
    -- Logic to handle when all class skill lines are at max rank
end
