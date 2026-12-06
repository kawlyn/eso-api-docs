+++
title = "AppendAvAObjective"
api_version = "101051"
category = "General"
+++

# AppendAvAObjective

Appends Alliance War objective information to a tooltip.

## Signature

```lua
AppendAvAObjective(*integer* _queryType_, *integer* _keepId_, *integer* _objectiveId_, *[ObjectivePinTier|#ObjectivePinTier]* _objectivePinTier_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| queryType | integer | The type of query or context for the objective. |
| keepId | integer | The ID of the keep associated with the objective. |
| objectiveId | integer | The ID of the specific objective. |
| objectivePinTier | [ObjectivePinTier|#ObjectivePinTier] | The tier of the objective pin. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ZO_WorldMap_GetTooltipForMode(ZO_MAP_TOOLTIP_MODE.INFORMATION):AppendAvAObjective(pin:GetBattlegroundContext(), pin:GetObjectiveKeepId(), pin:GetObjectiveObjectiveId(), objectivePinTier)
