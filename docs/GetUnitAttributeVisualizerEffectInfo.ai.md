+++
title = "GetUnitAttributeVisualizerEffectInfo"
api_version = "101051"
category = "General"
+++

# GetUnitAttributeVisualizerEffectInfo

Retrieves the current value, maximum value, and sequence ID for a specific unit's attribute visualizer effect.

## Signature

```lua
GetUnitAttributeVisualizerEffectInfo(string unitTag, UnitAttributeVisual unitAttributeVisual, DerivedStats statType, Attributes attributeType, CombatMechanicFlags powerType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to query. |
| unitAttributeVisual | UnitAttributeVisual | The type of visualizer to query. |
| statType | DerivedStats | The derived stat type to query. |
| attributeType | Attributes | The attribute type to query. |
| powerType | CombatMechanicFlags | The combat mechanic flag to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| value | number:nilable | The current value of the effect. |
| maxValue | number:nilable | The maximum value of the effect. |
| sequenceId | integer:nilable | The sequence ID of the effect. |

## Example

```lua
local value, maxValue, sequenceId = GetUnitAttributeVisualizerEffectInfo("player", UNIT_ATTRIBUTE_VISUAL_HEALTH, DERIVED_STAT_HEALTH, ATTRIBUTE_HEALTH, COMBAT_MECHANIC_FLAG_NONE)
