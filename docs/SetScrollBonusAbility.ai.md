+++
title = "SetScrollBonusAbility"
api_version = "101051"
category = "General"
+++

# SetScrollBonusAbility

Sets the scroll bonus ability information for a tooltip.

## Signature

```lua
SetScrollBonusAbility(*[Alliance|#Alliance]* _alliance_, *[ObjectiveType|#ObjectiveType]* _artifactType_, *luaindex* _bonusIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| alliance | [Alliance|#Alliance] | The player's alliance. |
| artifactType | [ObjectiveType|#ObjectiveType] | The type of scroll bonus. |
| bonusIndex | luaindex | The index of the bonus. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SkillTooltip:SetScrollBonusAbility(GetUnitAlliance("player"), OBJECTIVE_ARTIFACT_DEFENSIVE, 1)
