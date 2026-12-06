+++
title = "HasMaxRankInAnyClassSkillLine"
api_version = "101051"
category = "General"
+++

# HasMaxRankInAnyClassSkillLine

Checks if the player has reached the maximum rank in any class skill line.

## Signature

```lua
HasMaxRankInAnyClassSkillLine()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasMaxRankInAnyClassSkillLine | bool | True if the player has reached the maximum rank in any class skill line. |

## Example

```lua
local hasMaxRankInAnyClassSkillLine = HasMaxRankInAnyClassSkillLine()
if hasMaxRankInAnyClassSkillLine then
    -- Handle logic
end
