+++
title = "GenerateAvAObjectiveConditionTooltipLine"
api_version = "101051"
category = "General"
+++

# GenerateAvAObjectiveConditionTooltipLine

Generates the text and color information for a tooltip line describing an Alliance War objective.

## Signature

```lua
GenerateAvAObjectiveConditionTooltipLine(*[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _bgQueryType_, *integer* _keepId_, *integer* _objectiveId_, *[ObjectivePinTier|#ObjectivePinTier]* _objectivePinTier_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bgQueryType | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | Determines the context of the battleground query. |
| keepId | integer | Identifies the keep. |
| objectiveId | integer | Identifies the objective. |
| objectivePinTier | [ObjectivePinTier|#ObjectivePinTier] | Determines the tier of the objective pin. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The text string for the tooltip line. |
| interfaceColorType | [InterfaceColorType|#InterfaceColorType] | The type of interface color to use. |
| color | integer | The specific color value. |

## Example

```lua
local text, interfaceColorType, color = GenerateAvAObjectiveConditionTooltipLine(queryType, keepId, objectiveId, objectivePinTier)
