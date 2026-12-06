+++
title = "GetAllUnitAttributeVisualizerEffectInfo"
api_version = "101051"
category = "General"
+++

# GetAllUnitAttributeVisualizerEffectInfo

Returns information about attribute visualizers for a specific unit.

## Signature

```lua
GetAllUnitAttributeVisualizerEffectInfo(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The tag of the unit to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unitAttributeVisual | UnitAttributeVisual | The type of unit attribute visual. |
| statType | DerivedStats | The derived stat type. |
| attributeType | Attributes | The attribute type. |
| powerType | CombatMechanicFlags | The combat mechanic flag. |
| value | number | The current value. |
| maxValue | number | The maximum value. |

## Example

No examples found in call sites.
