+++
title = "GetChampionSkillCurrentBonusText"
api_version = "101051"
category = "General"
+++

# GetChampionSkillCurrentBonusText

Returns the text string describing the current bonus for a champion skill based on the specified number of pending points.

## Signature

```lua
GetChampionSkillCurrentBonusText(*integer* _championSkillId_, *integer* _numPendingPoints_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The ID of the champion skill. |
| numPendingPoints | integer | The number of pending points to evaluate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentBonus | string | The text string for the current bonus, or an empty string if no bonus applies. |

## Example

```lua
local bonusText = GetChampionSkillCurrentBonusText(12345, 1)
if bonusText ~= "" then
    print(bonusText)
end
